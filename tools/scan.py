#!/usr/bin/env python3
"""扫描站点公开接口，断点续跑。
  New-API 系：/api/status（站名、版本、充值价）+ /api/pricing（价格、缓存倍率、分组数与价差）
  Sub2API   ：/api/v1/settings/public（站名、版本）+ /api/v1/model-plaza（价格、缓存价、分组数与价差）
用法: python3 tools/scan.py <域名清单.txt> <输出.json> [--workers 24] [--all-groups]
默认每个模型取“可用分组里最便宜的非免费分组”作为参考价，同时记录 n_groups 与最高组价 max_input/max_call；
使用 --all-groups 可按 (model, group) 保留全部分组报价。
优先校验证书并在结果中记录 tls_ok，按主机限速，使用诚实项目 UA。
"""
import argparse
import concurrent.futures as cf
import datetime
import json
import os
import sys
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import HostThrottle, clean_site_name, clean_text, fetch_with_tls, num  # noqa: E402

HEADERS = {'Accept': 'application/json'}
THROTTLE = HostThrottle(min_interval=0.4)


class Down(Exception):
    """连接层失败（DNS/拒绝/超时/TLS），该主机其余接口不用再试。"""


def fetch_json(url, timeout=8, *, strict_tls=False, throttle=THROTTLE):
    """请求公开 JSON 接口，返回 (data, tls_ok)。HTTP 4xx/5xx 返回 (None, tls_ok)。"""
    try:
        _, body, tls_ok, _ = fetch_with_tls(
            url, headers=HEADERS, timeout=timeout, max_bytes=8_000_000,
            allow_insecure_fallback=not strict_tls, throttle=throttle,
        )
    except urllib.error.HTTPError:
        return None, None
    except Exception as e:
        raise Down(str(e))
    try:
        return json.loads(body), tls_ok
    except ValueError:
        return None, tls_ok


def parse_status(j):
    """New-API / One-API 的 /api/status：只取站名、版本、充值价、是否自用/演示。"""
    d = (j or {}).get('data') if isinstance(j, dict) else None
    if not isinstance(d, dict) or not any(k in d for k in ('system_name', 'quota_per_unit', 'version')):
        return None
    raw_name = clean_text(d.get('system_name'), 80)
    return dict(
        name=clean_site_name(raw_name) or raw_name,
        version=clean_text(d.get('version'), 40),
        topup=num(d.get('price')),
        topup_cny=topup_cny(d),
        self_use=bool(d.get('self_use_mode_enabled')),
        demo=bool(d.get('demo_site_enabled')),
    )


def topup_cny(d):
    """充值价换算成“元 / 1 美元额度”。经典 New-API 的 price 就是元；部分分支用美元收款
    （payment_currency_symbol='$'），要乘站点自己的 usd_exchange_rate；币种不明（CUSTOM 等）返回 None。"""
    price = num(d.get('price'))
    if not price or price <= 0 or d.get('enable_online_topup') is False:
        return None
    sym = str(d.get('payment_currency_symbol') or '').strip()
    cur = str(d.get('currency_type') or '').upper()
    if sym in ('$', 'US$', 'USD') or (cur == 'USD' and sym in ('$', '')):
        if not sym and cur == 'USD':
            return None  # 只有 currency_type=USD、没有收款符号：可能只是额度显示单位，不确定
        rate = num(d.get('usd_exchange_rate'))
        return price * rate if rate and 3 <= rate <= 10 else None
    if cur == 'CUSTOM' or (sym and sym not in ('¥', '￥', 'CNY', 'RMB')):
        return None
    return price


def parse_settings(j):
    """Sub2API 的 /api/v1/settings/public：只取站名、版本、是否开放注册/模型广场。不取任何联系方式。"""
    d = (j or {}).get('data') if isinstance(j, dict) else None
    if not isinstance(d, dict) or 'site_name' not in d:
        return None
    raw_name = clean_text(d.get('site_name'), 80)
    return dict(
        name=clean_site_name(raw_name) or raw_name,
        version=clean_text(d.get('version'), 40),
        registration=bool(d.get('registration_enabled')),
        plaza=bool(d.get('model_plaza_enabled')),
    )


def r6(x):
    return None if x is None else float('%.6g' % x)


def parse_newapi(j, *, all_groups=False):
    if not isinstance(j, dict) or not isinstance(j.get('data'), list):
        return None
    gr = {clean_text(k, 80): num(v) for k, v in (j.get('group_ratio') or {}).items() if num(v) is not None}
    usable = {clean_text(k, 80) for k in (j.get('usable_group') or {}).keys()} if isinstance(j.get('usable_group'), dict) else set()
    out = []
    for m in j['data']:
        if not isinstance(m, dict) or not m.get('model_name'):
            continue
        model_name = clean_text(m['model_name'])
        if not model_name:
            continue
        eg = [clean_text(g, 80) for g in (m.get('enable_groups') or []) if clean_text(g, 80)]
        if not eg and 'default' in gr:
            eg = ['default']
        cand = [(g, gr[g]) for g in eg if g in gr and (not usable or g in usable)] or \
               [(g, gr[g]) for g in eg if g in gr]
        paid = [x for x in cand if x[1] > 0]
        is_call = m.get('quota_type') == 1
        mr, cr = num(m.get('model_ratio')), num(m.get('completion_ratio'))
        cache_ratio = num(m.get('cache_ratio'))
        mp = num(m.get('model_price'))

        def build_rec(g, ratio, n_groups=None, max_input=None):
            rec = dict(
                model=model_name, group=g, group_ratio=ratio, model_ratio=mr,
                input=None, output=None, call=None, cache_read=None,
                billing='call' if is_call else 'token',
                n_groups=n_groups, max_input=max_input,
            )
            if is_call:
                rec['call'] = r6(mp * ratio) if (mp is not None and ratio is not None) else None
            else:
                if mr is not None and ratio is not None:
                    inp = mr * ratio * 2
                    rec['input'] = r6(inp)
                    rec['output'] = r6(inp * cr) if cr is not None else None
                    if cache_ratio is not None and 0 < cache_ratio <= 10:
                        rec['cache_read'] = r6(inp * cache_ratio)
            return rec

        if all_groups and cand:
            for g, ratio in sorted(cand, key=lambda x: (x[1] <= 0, x[1], x[0])):
                out.append(build_rec(g, ratio, n_groups=len(cand)))
            continue

        if paid:
            g, ratio = min(paid, key=lambda x: (x[1], x[0]))
            max_ratio = max(x[1] for x in paid)
        elif cand:
            g, ratio = cand[0]
            max_ratio = ratio
        else:
            g, ratio, max_ratio = '', None, None

        max_inp = None
        if not is_call and mr is not None and max_ratio is not None and len(paid) > 1:
            max_inp = r6(mr * max_ratio * 2)
        out.append(build_rec(g, ratio, n_groups=(len(cand) or None), max_input=max_inp))
    return out or None


def parse_sub2api(j, *, all_groups=False):
    data = (j or {}).get('data') if isinstance(j, dict) else None
    if not isinstance(data, dict) or not isinstance(data.get('groups'), list):
        return None
    per_model = {}
    all_rows = []
    for g in data['groups']:
        if not isinstance(g, dict):
            continue
        gname = clean_text(g.get('name'), 80)
        rm = num(g.get('rate_multiplier'))
        rm = 1.0 if rm is None else rm
        excl = bool(g.get('is_exclusive'))
        for m in g.get('models') or []:
            if not isinstance(m, dict) or not m.get('name'):
                continue
            model_name = clean_text(m['name'])
            if not model_name:
                continue
            p = m.get('pricing') or {}
            rec = dict(
                model=model_name, group=gname, group_ratio=rm, model_ratio=None,
                input=None, output=None, call=None, cache_read=None, billing='token',
                n_groups=None, max_input=None,
            )
            prq = num(p.get('per_request_price'))
            if (p.get('billing_mode') not in (None, 'token')) and prq is not None:
                rec['billing'] = 'call'
                rec['call'] = r6(prq * rm)
                key = rec['call']
            else:
                i, o = num(p.get('input_price')), num(p.get('output_price'))
                if i is None:
                    continue
                rec['input'] = r6(i * rm * 1e6)
                rec['output'] = r6(o * rm * 1e6) if o is not None else None
                crp = num(p.get('cache_read_price'))
                if crp is None:
                    crp = num(p.get('cached_input_price'))
                if crp is not None and crp >= 0:
                    rec['cache_read'] = r6(crp * rm * 1e6)
                key = rec['input']
            score = (excl, rm <= 0, key if key is not None else 1e18, gname)
            all_rows.append(rec)
            per_model.setdefault(model_name, []).append((score, rec))

    if all_groups:
        return all_rows or None

    out = []
    for model_name, entries in per_model.items():
        entries.sort(key=lambda x: x[0])
        best_rec = dict(entries[0][1])
        best_rec['n_groups'] = len(entries)
        paid_inputs = [e[1]['input'] for e in entries if e[1]['billing'] == 'token' and (e[1]['input'] or 0) > 0]
        if len(paid_inputs) > 1:
            best_rec['max_input'] = max(paid_inputs)
        out.append(best_rec)
    return out or None


def parse_provider_pricing(j, *, all_groups=False):
    """解析公开只读 /api/provider/pricing（schema_version 1.x，如北洛API）。
    返回 (rows, meta) 或 (None, None)。当 currency=CNY 时记 topup_cny=1.0（按 1:1 保留实付人民币原值）。
    """
    data = (j or {}).get('data') if isinstance(j, dict) else None
    if not isinstance(data, dict) or not isinstance(data.get('models'), list):
        return None, None
    currency = clean_text(data.get('currency'), 16).upper()
    default_unit = clean_text(data.get('price_unit'), 32).lower() or 'per_1m_tokens'
    meta = dict(
        name=clean_site_name(data.get('site_name')),
        currency=currency,
        topup_cny=(1.0 if currency == 'CNY' else None),
    )
    per_model = {}
    all_rows = []
    for m in data['models']:
        if not isinstance(m, dict) or m.get('enabled') is False:
            continue
        model_name = clean_text(m.get('model_name'))
        if not model_name:
            continue
        gname = clean_text(m.get('group_name'), 80)
        unit = clean_text(m.get('price_unit'), 32).lower() or default_unit
        up = num(m.get('unit_price'))
        inp = num(m.get('input_price'))
        outp = num(m.get('output_price'))
        cinp = num(m.get('cache_input_price'))
        rec = dict(
            model=model_name, group=gname, group_ratio=None, model_ratio=None,
            input=None, output=None, call=None, cache_read=None, billing='token',
            n_groups=None, max_input=None,
        )
        if unit == 'per_call' or (up is not None and inp is None):
            if up is None:
                continue
            rec['billing'] = 'call'
            rec['call'] = r6(up)
            key = rec['call']
        else:
            if inp is None:
                continue
            rec['input'] = r6(inp)
            rec['output'] = r6(outp) if outp is not None else None
            if cinp is not None and cinp >= 0:
                rec['cache_read'] = r6(cinp)
            key = rec['input']
        score = (key is None or key <= 0, key if key is not None else 1e18, gname)
        all_rows.append(rec)
        per_model.setdefault(model_name, []).append((score, rec))

    if all_groups:
        return (all_rows or None), meta

    out = []
    for model_name, entries in per_model.items():
        entries.sort(key=lambda x: x[0])
        best_rec = dict(entries[0][1])
        best_rec['n_groups'] = len(entries)
        paid_inputs = [e[1]['input'] for e in entries if e[1]['billing'] == 'token' and (e[1]['input'] or 0) > 0]
        if len(paid_inputs) > 1:
            best_rec['max_input'] = max(paid_inputs)
        out.append(best_rec)
    return (out or None), meta


ONLY = None
ALL_GROUPS = False
STRICT_TLS = False


def work(host):
    res = {}
    tls_vals = []

    def get(url):
        data, tls_ok = fetch_json(url, strict_tls=STRICT_TLS)
        if tls_ok is not None:
            tls_vals.append(tls_ok)
        return data

    try:
        st = parse_status(get('https://%s/api/status' % host))
        if ONLY == 'status':
            if st:
                res['status'] = st
            else:
                se = parse_settings(get('https://%s/api/v1/settings/public' % host))
                if se:
                    res['settings'] = se
            raise Down('status-only')
        if st:
            res['status'] = st
            p = parse_newapi(get('https://%s/api/pricing' % host), all_groups=ALL_GROUPS)
            if p:
                res['pricing'] = p
        else:
            se = parse_settings(get('https://%s/api/v1/settings/public' % host))
            if se:
                res['settings'] = se
            p = parse_sub2api(get('https://%s/api/v1/model-plaza' % host), all_groups=ALL_GROUPS)
            if p:
                res['plaza'] = p
            if not se and not p:  # 没有 status 也不是 Sub2API：仍试一次 pricing（部分魔改站关了 status）
                p = parse_newapi(get('https://%s/api/pricing' % host), all_groups=ALL_GROUPS)
                if p:
                    res['pricing'] = p
        if not any(k in res for k in ('pricing', 'plaza')):
            pp, pm = parse_provider_pricing(get('https://%s/api/provider/pricing' % host), all_groups=ALL_GROUPS)
            if pp:
                res['provider_pricing'] = pp
                if pm:
                    res['provider_meta'] = pm
    except Down:
        pass
    if res:
        res['checked'] = datetime.date.today().isoformat()
        if tls_vals:
            res['tls_ok'] = all(tls_vals)
    return host, (res or None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--workers', type=int, default=24)
    ap.add_argument('--only', choices=['status'], help='只刷新站点信息（站名/版本/充值价），不取价格')
    ap.add_argument('--all-groups', action='store_true', help='按 (model, group) 保留全部可用分组报价')
    ap.add_argument('--strict-tls', action='store_true', help='禁用无效证书回退，严格校验证书')
    a = ap.parse_args()
    global ONLY, ALL_GROUPS, STRICT_TLS
    ONLY, ALL_GROUPS, STRICT_TLS = a.only, a.all_groups, a.strict_tls
    hosts = [x.strip() for x in open(a.src, encoding='utf-8') if x.strip()]
    res = json.load(open(a.out, encoding='utf-8')) if os.path.exists(a.out) else {}
    done_p = a.out + '.done'
    done = {x.strip() for x in open(done_p, encoding='utf-8')} if os.path.exists(done_p) else set()
    todo = [h for h in hosts if h not in done]
    print('todo', len(todo), 'of', len(hosts), flush=True)
    n = 0
    with open(done_p, 'a', encoding='utf-8') as dfh, cf.ThreadPoolExecutor(a.workers) as ex:
        for h, r in ex.map(work, todo):
            n += 1
            dfh.write(h + '\n')
            if r:
                res[h] = r
            if n % 500 == 0:
                dfh.flush()
                json.dump(res, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False)
                print('progress', n, 'hits', len(res), flush=True)
    json.dump(res, open(a.out, 'w', encoding='utf-8'), ensure_ascii=False)
    print('done', n, 'hits', len(res))


if __name__ == '__main__':
    main()
