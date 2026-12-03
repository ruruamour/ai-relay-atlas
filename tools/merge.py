#!/usr/bin/env python3
"""把 scan.py 的结果并入主表，并把已有站点的价格变更追加到按月价格历史。
- 有价格：已有站点用新快照整体替换该站报价，同时将新旧差异写入 data/relays/price-changes/YYYY-MM.csv；新站点追加。
- 只有站点信息（/api/status 或 Sub2API 设置）没有公开价格：已有站点只更新站名/版本/充值价；
  新站点仅在“已知目录收录”或“有自定义站名且非自用/演示/非微信服务器”时收录。
别名域名的报价单独保存，是否同一站由 dedupe 判断（价格表差异大的不会合并）。合并后请运行 tools/build.sh。
用法: python3 tools/merge.py <scan.json> [--via scan|...] [--no-history]
"""
import argparse
import csv
import datetime
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    MODEL_COLS, MODELS, PRICE_CHANGE_COLS, PRICE_CHANGES_DIR, RELAY_COLS, RELAYS,
    SOURCES, classify_channel, clean_site_name, clean_text, detect_notice_tag,
    fmt, has_secret, is_generic_name, is_non_relay_name, model_base, num,
    read_csv, valid_topup, write_csv,
)


def rows_from(blob):
    seen, out = set(), []
    for key, src in (
        ('pricing', 'newapi:/api/pricing'),
        ('plaza', 'sub2api:/api/v1/model-plaza'),
        ('provider_pricing', 'provider:/api/provider/pricing'),
    ):
        for x in blob.get(key) or []:
            m = clean_text(x.get('model'))
            g = clean_text(x.get('group'), 80)
            if not m or has_secret(m, g):
                continue
            dedupe_key = (m, g.lower())
            if dedupe_key in seen:
                continue
            seen.add(dedupe_key)
            out.append(dict(
                model=m,
                billing=x.get('billing') or 'token',
                input_usd_m=fmt(x.get('input')),
                output_usd_m=fmt(x.get('output')),
                call_usd=fmt(x.get('call')),
                group=g,
                group_ratio=fmt(x.get('group_ratio')),
                model_ratio=fmt(x.get('model_ratio')),
                source=src,
                flag='',
                last_checked=clean_text(blob.get('checked'), 20),
                cache_read_usd_m=fmt(x.get('cache_read')),
                channel_type=classify_channel(g, m),
                n_groups=str(x['n_groups']) if x.get('n_groups') else '',
                max_input_usd_m=fmt(x.get('max_input')),
            ))
    return out


def meta_from(blob):
    st, se, pm = blob.get('status') or {}, blob.get('settings') or {}, blob.get('provider_meta') or {}
    m = st or se or pm
    if not m:
        return None
    raw_name = clean_text((st or se or pm).get('name'), 120)
    tls_ok = blob.get('tls_ok')
    topup_known = 'topup_cny' in st or (pm.get('topup_cny') is not None)
    topup_val = st.get('topup_cny') if 'topup_cny' in st else pm.get('topup_cny')
    return dict(
        raw_name=raw_name,
        name=clean_site_name(raw_name),
        notice_tag=detect_notice_tag(raw_name),
        version=clean_text((st or se).get('version'), 40),
        topup=topup_val,
        topup_known=topup_known,
        system='Sub2API' if se else ('New-API/One-API' if st else ''),
        tls_ok=('Y' if tls_ok is True else ('N' if tls_ok is False else '')),
        non_relay=is_non_relay_name(raw_name),
        public=not (st.get('self_use') or st.get('demo')) and (not se or se.get('registration') or se.get('plaza')),
    )


def _row_price(row):
    return num(row.get('call_usd')) if row.get('billing') == 'call' else num(row.get('input_usd_m'))


def diff_domain_quotes(domain, old_rows, new_rows, date_str):
    """计算单站新旧报价快照差异，用于写入按月价格历史。"""
    if not old_rows:
        return []
    old_map = {}
    for r in old_rows:
        k = (r['model'], r.get('billing') or 'token')
        p = _row_price(r)
        if k not in old_map or (p is not None and (old_map[k][0] is None or p < old_map[k][0])):
            old_map[k] = (p, r.get('model_base') or model_base(r['model']))
    new_map = {}
    for r in new_rows:
        k = (r['model'], r.get('billing') or 'token')
        p = _row_price(r)
        if k not in new_map or (p is not None and (new_map[k][0] is None or p < new_map[k][0])):
            new_map[k] = (p, r.get('model_base') or model_base(r['model']))

    changes = []
    for k in sorted(set(old_map) | set(new_map)):
        model, billing = k
        if k not in old_map:
            np_, mb = new_map[k]
            changes.append(dict(date=date_str, domain=domain, model=model, model_base=mb,
                                billing=billing, event='added', old_price='', new_price=fmt(np_)))
        elif k not in new_map:
            op, mb = old_map[k]
            changes.append(dict(date=date_str, domain=domain, model=model, model_base=mb,
                                billing=billing, event='removed', old_price=fmt(op), new_price=''))
        else:
            op, _ = old_map[k]
            np_, mb = new_map[k]
            if op != np_ and not (op is not None and np_ is not None and abs(op - np_) <= max(1e-9, abs(op) * 1e-3)):
                changes.append(dict(date=date_str, domain=domain, model=model, model_base=mb,
                                    billing=billing, event='changed', old_price=fmt(op), new_price=fmt(np_)))
    return changes


def append_price_changes(changes, changes_dir=PRICE_CHANGES_DIR):
    if not changes:
        return 0
    by_month = {}
    for c in changes:
        ym = (c.get('date') or datetime.date.today().isoformat())[:7]
        by_month.setdefault(ym, []).append(c)
    os.makedirs(changes_dir, exist_ok=True)
    for ym, items in sorted(by_month.items()):
        p = os.path.join(changes_dir, f'{ym}.csv')
        exists = os.path.exists(p) and os.path.getsize(p) > 0
        with open(p, 'a', newline='', encoding='utf-8') as fh:
            w = csv.DictWriter(fh, fieldnames=PRICE_CHANGE_COLS, extrasaction='ignore', lineterminator='\n')
            if not exists:
                w.writeheader()
            for r in items:
                w.writerow({c: clean_text(r.get(c, '')) for c in PRICE_CHANGE_COLS})
    return len(changes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('scan_json')
    ap.add_argument('--via', default='scan', choices=['scan', 'crtsh', 'urlscan', 'gitlab', 'npm', 'huggingface', 'bing',
                                                      'directory', 'veridrop', 'github-list', 'contact', 'browser'])
    ap.add_argument('--no-history', action='store_true', help='不追加价格变更历史')
    a = ap.parse_args()
    data = json.load(open(a.scan_json, encoding='utf-8'))
    relays = read_csv(RELAYS)
    rows = read_csv(MODELS)
    info = {r['domain']: r for r in relays}
    api_of = {r['api_host']: r['domain'] for r in relays if r.get('api_host')}
    known = set()
    for f in ('veridrop-domains.json', 'github-list-domains.json'):
        p = os.path.join(SOURCES, f)
        if os.path.exists(p):
            known |= set(json.load(open(p, encoding='utf-8')))

    snap, metas = {}, {}
    for host, blob in data.items():
        can = api_of.get(host) or host
        new = rows_from(blob)
        if new:
            pri = (host == (info.get(can) or {}).get('api_host'), host == can, len(new))
            if can not in snap or pri > snap[can][0]:
                snap[can] = (pri, host, new, clean_text(blob.get('checked'), 20) or datetime.date.today().isoformat())
        mt = meta_from(blob)
        if mt and (can not in metas or host == can):
            metas[can] = mt

    old_by_domain = {}
    kept = []
    for r in rows:
        if r['domain'] in snap:
            old_by_domain.setdefault(r['domain'], []).append(r)
        else:
            kept.append(r)

    added = updated_meta = 0
    all_changes = []
    for can, (_, host, new, checked_date) in snap.items():
        for r in new:
            r['domain'] = can
            r['model_base'] = model_base(r['model'])
        if not a.no_history and can in old_by_domain:
            all_changes.extend(diff_domain_quotes(can, old_by_domain[can], new, checked_date))
        kept.extend(new)
        if can not in info:
            added += 1
            info[can] = dict(domain=can, discovered_via=a.via)
            relays.append(info[can])
        if host != can:
            info[can]['api_host'] = host

    for can, mt in metas.items():
        if mt['non_relay'] and can not in snap:
            continue
        if can not in info:
            ok = mt['public'] and (can in known or (mt['name'] and not is_generic_name(mt['name'])))
            if not ok:
                continue
            added += 1
            info[can] = dict(domain=can, discovered_via=a.via)
            relays.append(info[can])
        r = info[can]
        if mt['name'] and not is_generic_name(mt['name']) and not has_secret(mt['name']):
            r['name'] = mt['name']
        if mt['notice_tag']:
            tags = [t for t in (r.get('tags') or '').split(',') if t]
            if mt['notice_tag'] not in tags:
                tags.append(mt['notice_tag'])
            r['tags'] = ','.join(tags)
        if mt['version']:
            r['version'] = mt['version']
        if mt['topup_known']:  # 旧格式扫描结果没有币种信息，不覆盖
            r['topup_cny_per_usd'] = fmt(valid_topup(mt['topup'])) if valid_topup(mt['topup']) else ''
        if r.get('system') not in ('New-API', 'Sub2API'):
            r['system'] = mt['system']
        if mt['tls_ok']:
            r['tls_ok'] = mt['tls_ok']
        updated_meta += 1

    write_csv(MODELS, MODEL_COLS, kept)
    write_csv(RELAYS, RELAY_COLS, relays)
    logged = 0 if a.no_history else append_price_changes(all_changes)
    print('价格快照 %d 站，站点信息 %d 站，新增 %d 站；报价行 %d → %d；价格变更历史 +%d' %
          (len(snap), updated_meta, added, len(rows), len(kept), logged))


if __name__ == '__main__':
    main()
