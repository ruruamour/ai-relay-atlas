#!/usr/bin/env python3
"""从本地 CSV（或可选本地 SQLite 缓存）查询模型报价、渠道、站点、别名与发卡店铺。用法见 tools/README.md。"""
import argparse
import csv
import datetime as dt
import json
import math
import os
import sqlite3
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    ALIASES, FAMILY_NAME, FAMILY_ORDER, MODELS, RANK_EXCLUDED_FLAGS,
    RELAYS, family, fmt, iter_csv, num, path, topup_map,
)

BILLING = {'token': '按量', 'call': '按次'}
SHOPS = path('data', 'shops', 'shops.csv')
PRODUCTS = path('data', 'shops', 'products.csv')
SQLITE_CACHE = path('data', '.cache', 'atlas.sqlite')


def amount(raw):
    value = num(raw)
    if value is not None and math.isfinite(value) and value >= 0:
        return value
    return None


def price(row):
    if row['billing'] == 'call':
        return amount(row['call_usd'])
    if row['billing'] == 'token':
        return amount(row['input_usd_m'])
    return None


def _file_sig(p):
    if not os.path.exists(p):
        return ''
    st = os.stat(p)
    return f'{st.st_size}:{int(st.st_mtime)}'


def _open_fresh_sqlite():
    """若本地 SQLite 缓存存在且与当前 CSV 同步，返回只读连接；否则返回 None。"""
    if not os.path.exists(SQLITE_CACHE):
        return None
    try:
        conn = sqlite3.connect(f'file:{SQLITE_CACHE}?mode=ro', uri=True)
        conn.row_factory = sqlite3.Row
        meta = dict(conn.execute('SELECT k, v FROM _meta').fetchall())
        if (meta.get('sig:models') == _file_sig(MODELS)
                and meta.get('sig:relays') == _file_sig(RELAYS)
                and meta.get('sig:aliases') == _file_sig(ALIASES)):
            return conn
        conn.close()
    except sqlite3.Error:
        pass
    return None


def _alive_domains():
    ok = set()
    for r in iter_csv(RELAYS):
        try:
            code = int(r.get('http_status') or '')
        except ValueError:
            continue
        if 200 <= code < 400:
            ok.add(r['domain'])
    return ok


def _date_cutoff(max_age_days):
    if max_age_days is None:
        return None
    return (dt.date.today() - dt.timedelta(days=max_age_days)).isoformat()


def _row_passes_filters(row, alive_set, cutoff_date, channel):
    if alive_set is not None and row['domain'] not in alive_set:
        return False
    if cutoff_date is not None:
        checked = (row.get('last_checked') or '').strip()
        if not checked or checked < cutoff_date:
            return False
    if channel:
        ch = (row.get('channel_type') or '').strip().lower()
        if ch != channel:
            return False
    return True


def _emit_structured(rows, fmt_mode, fieldnames):
    if fmt_mode == 'json':
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return
    if fmt_mode == 'csv':
        w = csv.DictWriter(sys.stdout, fieldnames=fieldnames, extrasaction='ignore', lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


class Quotes:
    """同一计价单位的匹配统计，每站只保留最低的可用报价。"""

    def __init__(self):
        self.count = 0
        self.sites = set()
        self.groups = set()
        self.bases = set()
        self.best = {}

    def add(self, row, args):
        domain = row['domain']
        self.count += 1
        selected = args.billing is None or args.billing == row['billing']
        if args.mode == 'model' or selected:
            self.bases.add(row['model_base'])
        if not selected:
            return
        if args.mode == 'group':
            self.sites.add(domain)
            self.groups.add(row['group'])

        value = price(row)
        if value is None:
            return
        flags = (row.get('flag') or '').split('+')
        if not args.all and (value == 0 or not RANK_EXCLUDED_FLAGS.isdisjoint(flags)):
            return
        if domain not in self.best or value < self.best[domain][0]:
            self.best[domain] = (value, row)


def show_prices(a, matches, mode):
    quotes = matches[mode]
    out_fmt = a.output_format
    other = 'call' if mode == 'token' else 'token'
    if out_fmt == 'table' and other in matches:
        print(f'另有 {matches[other].count} 行{BILLING[other]}报价，可用 --{other} 查看。')
    if not quotes.count:
        if out_fmt != 'table':
            _emit_structured([], out_fmt, ['domain', 'billing', 'nominal_usd', 'output_usd', 'cache_read_usd_m',
                                           'topup_cny_per_usd', 'real_cny', 'flag', 'channel_type', 'group', 'model', 'last_checked'])
        else:
            print(f'没有匹配的{BILLING[mode]}报价。')
        return
    if not quotes.best:
        if out_fmt != 'table':
            _emit_structured([], out_fmt, ['domain', 'billing', 'nominal_usd', 'output_usd', 'cache_read_usd_m',
                                           'topup_cny_per_usd', 'real_cny', 'flag', 'channel_type', 'group', 'model', 'last_checked'])
        else:
            hint = '' if a.all else ' 可用 --all 纳入带标记的报价。'
            print(f'没有可用于排名的{BILLING[mode]}报价。{hint}')
        return

    topups = topup_map()
    converted = {}
    for domain, (value, _) in quotes.best.items():
        if domain in topups:
            cny = value * topups[domain]
            if math.isfinite(cny):
                converted[domain] = cny
    if a.cny:
        sites = sorted(converted, key=lambda d: (converted[d], d))
        order = '按实付 ¥ 升序，仅含公开有效充值价的站'
    else:
        sites = sorted(quotes.best, key=lambda d: (quotes.best[d][0], d))
        order = '按名义 $ 升序'
    if not sites:
        if out_fmt != 'table':
            _emit_structured([], out_fmt, ['domain', 'billing', 'nominal_usd', 'output_usd', 'cache_read_usd_m',
                                           'topup_cny_per_usd', 'real_cny', 'flag', 'channel_type', 'group', 'model', 'last_checked'])
        else:
            print(f'有 {len(quotes.best)} 站提供报价，均缺少可用于排名的实付价。')
        return

    if out_fmt != 'table':
        records = []
        for domain in sites[:a.n]:
            value, row = quotes.best[domain]
            out_val = amount(row.get('output_usd_m')) if mode == 'token' else None
            records.append(dict(
                domain=domain,
                billing=mode,
                nominal_usd=fmt(value),
                output_usd=fmt(out_val) if out_val is not None else '',
                cache_read_usd_m=row.get('cache_read_usd_m') or '',
                topup_cny_per_usd=fmt(topups.get(domain)) if domain in topups else '',
                real_cny=fmt(converted[domain]) if domain in converted else '',
                flag=row.get('flag') or '',
                channel_type=row.get('channel_type') or '',
                group=row.get('group') or '',
                model=row.get('model') or '',
                last_checked=row.get('last_checked') or '',
            ))
        _emit_structured(records, out_fmt, list(records[0].keys()) if records else [])
        return

    unit = '每次调用' if mode == 'call' else '每百万 token，按输入价排名'
    flags = '含带标记的报价' if a.all else '已排除福利、占位、零价和异常低价'
    print(f'{len(sites)} 个站（{unit}，{order}，推算，{flags}）\n')
    columns = '%-32s %-12s %-11s %-9s %-10s %-12s %-22s %s'
    print(columns % ('站点', '名义$', '输出$', '充值¥/$', '实付¥', '标记', '分组', '原始模型名'))
    for domain in sites[:a.n]:
        value, row = quotes.best[domain]
        nominal = '$' + fmt(value) + ('/次' if mode == 'call' else '')
        output = '-'
        if mode == 'token' and amount(row.get('output_usd_m')) is not None:
            output = '$' + row['output_usd_m']
        real = '¥' + fmt(converted[domain]) if domain in converted else '-'
        grp = (row.get('group') or '-')[:22]
        print(columns % (domain, nominal, output, fmt(topups.get(domain)) or '-', real, row.get('flag') or '-',
                         grp, row['model']))
    if a.cny and len(quotes.best) > len(converted):
        skipped = len(quotes.best) - len(converted)
        print(f'\n（另有 {skipped} 个站未公开有效充值价，未参与实付排序，去掉 --cny 可按名义 $ 查看）')


def _iter_model_rows(exact_base=None):
    conn = _open_fresh_sqlite()
    if conn is not None:
        try:
            if exact_base is not None:
                cur = conn.execute('SELECT * FROM models WHERE lower(model_base) = ?', (exact_base,))
                rows = [dict(r) for r in cur.fetchall()]
                if rows:
                    for r in rows:
                        yield r
                    return
            for r in conn.execute('SELECT * FROM models'):
                yield dict(r)
            return
        finally:
            conn.close()
    yield from iter_csv(MODELS)


def cmd_model(a):
    q = a.q.strip().lower()
    alive_set = _alive_domains() if a.alive else None
    cutoff = _date_cutoff(a.max_age)
    channel = (a.channel or '').strip().lower()
    matches = defaultdict(Quotes)
    exact = False
    for row in _iter_model_rows(exact_base=q):
        base = row['model_base'].lower()
        if base == q:
            if not exact:
                matches.clear()
                exact = True
        elif exact or (q not in base and q not in row['model'].lower()):
            continue
        if not _row_passes_filters(row, alive_set, cutoff, channel):
            continue
        if row['billing'] in BILLING:
            matches[row['billing']].add(row, a)

    if not matches:
        if a.output_format != 'table':
            _emit_structured([], a.output_format, ['domain', 'billing', 'nominal_usd'])
        else:
            print(f'没有匹配 {a.q!r} 的模型报价。')
        return
    bases = sorted(set().union(*(quotes.bases for quotes in matches.values())))
    if a.output_format == 'table':
        print('匹配 %d 个基础模型（%s%s）' % (len(bases), ', '.join(bases[:8]), ' …' if len(bases) > 8 else ''))
    mode = a.billing or max(matches, key=lambda unit: matches[unit].count)
    show_prices(a, matches, mode)


def cmd_group(a):
    q = a.q.strip().lower()
    model = (a.model or '').strip().lower()
    alive_set = _alive_domains() if a.alive else None
    cutoff = _date_cutoff(a.max_age)
    channel = (a.channel or '').strip().lower()
    matches = defaultdict(Quotes)
    for row in _iter_model_rows():
        if row['billing'] not in BILLING:
            continue
        in_group = a.field != 'model' and q in (row.get('group') or '').lower()
        in_name = a.field != 'group' and q in row['model'].lower()
        if not (in_group or in_name):
            continue
        if model and model not in row['model_base'].lower() and model not in row['model'].lower():
            continue
        if not _row_passes_filters(row, alive_set, cutoff, channel):
            continue
        matches[row['billing']].add(row, a)

    if not matches:
        if a.output_format != 'table':
            _emit_structured([], a.output_format, ['domain', 'billing', 'nominal_usd'])
        else:
            print(f'没有符合渠道关键词 {a.q!r} 和筛选条件的报价。')
        return
    mode = a.billing or ('token' if 'token' in matches else 'call')
    quotes = matches[mode]
    if a.output_format == 'table':
        print(f'渠道 {a.q!r}（{BILLING[mode]}）匹配 {len(quotes.sites)} 站 · {len(quotes.groups)} 个分组名'
              f' · {len(quotes.bases)} 个模型 · {quotes.count} 行报价')
    show_prices(a, matches, mode)


def cmd_site(a):
    host = a.q.strip().lower().rstrip('.')
    domain = next((r['canonical'] for r in iter_csv(ALIASES) if r['alias'] == host), host)
    info = next((r for r in iter_csv(RELAYS) if r['domain'] == domain), None)
    if not info:
        if a.output_format != 'table':
            _emit_structured([], a.output_format, ['domain'])
        else:
            print(f'尚未收录 {host}（可用 find 查找）')
        return
    site_rows = []
    conn = _open_fresh_sqlite()
    if conn is not None:
        try:
            site_rows = [dict(r) for r in conn.execute('SELECT * FROM models WHERE domain = ?', (domain,)).fetchall()]
        finally:
            conn.close()
    else:
        site_rows = [row for row in iter_csv(MODELS) if row['domain'] == domain]

    if a.output_format == 'json':
        payload = dict(site=info, alias_of=(domain if domain != host else ''), models=site_rows[:a.n] if a.n else [])
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return
    if a.output_format == 'csv':
        cols = list(site_rows[0].keys()) if site_rows else ['domain', 'model', 'billing', 'input_usd_m']
        _emit_structured(site_rows, 'csv', cols)
        return

    if domain != host:
        print(f'{host} 是 {domain} 的别名')
    for k in ('domain', 'api_host', 'name', 'system', 'version', 'topup_cny_per_usd', 'discovered_via',
              'veridrop_score', 'n_models', 'families', 'aliases', 'backend_group', 'http_status',
              'latency_ms', 'fail_streak', 'tls_ok', 'last_checked', 'tags', 'notes'):
        if info.get(k):
            print('%-17s %s' % (k, info[k]))
    by = defaultdict(list)
    for row in site_rows:
        by[family(row['model_base'])].append(row)
    for c in FAMILY_ORDER:
        if c not in by:
            continue
        print('\n[%s] %d' % (FAMILY_NAME[c], len(by[c])))
        for r in sorted(by[c], key=lambda r: r['model'])[:a.n]:
            value = price(r)
            unit = '/次' if r['billing'] == 'call' else ''
            nominal = '$' + fmt(value) + unit if value is not None else '-'
            print('  %-40s %-11s %-10s %s' % (r['model'][:40], nominal, r['flag'] or '', (r.get('group') or '')[:30]))
        if len(by[c]) > a.n:
            print('  … 另 %d 个' % (len(by[c]) - a.n))


def cmd_find(a):
    q = a.q.strip().lower()
    alive_set = _alive_domains() if a.alive else None
    hits = []
    for r in iter_csv(RELAYS):
        if alive_set is not None and r['domain'] not in alive_set:
            continue
        if q in r['domain'] or q in (r.get('name') or '').lower():
            hits.append(dict(kind='site', domain=r['domain'], system=r.get('system') or '',
                             n_models=r.get('n_models') or '', name=r.get('name') or '',
                             http_status=r.get('http_status') or '', canonical=''))
    for r in iter_csv(ALIASES):
        if q in r['alias']:
            if alive_set is not None and r['canonical'] not in alive_set:
                continue
            hits.append(dict(kind='alias', domain=r['alias'], system='', n_models='',
                             name=r.get('reason') or '', http_status='', canonical=r['canonical']))
    if a.output_format != 'table':
        _emit_structured(hits[:a.n] if a.n else hits, a.output_format,
                         ['kind', 'domain', 'canonical', 'system', 'n_models', 'http_status', 'name'])
        return
    for h in hits:
        if h['kind'] == 'site':
            print('站点  %-34s %-8s 模型 %-5s %s' % (h['domain'], h['system'] or '-', h['n_models'], h['name'][:40]))
        else:
            print('别名  %-34s → %s (%s)' % (h['domain'], h['canonical'], h['name']))


def cmd_shop(a):
    q = a.q.strip().lower()
    cat_filter = (a.category or '').strip().lower()
    matched_shops = []
    for r in iter_csv(SHOPS):
        if q in (r.get('shop') or '').lower() or q in (r.get('domain') or '').lower() or q in (r.get('categories') or '').lower():
            if cat_filter and cat_filter not in (r.get('categories') or '').lower():
                continue
            matched_shops.append(r)

    matched_products = []
    for r in iter_csv(PRODUCTS):
        if a.in_stock and r.get('status') != 'in_stock':
            continue
        if cat_filter and cat_filter not in (r.get('category') or '').lower():
            continue
        if (q in (r.get('item') or '').lower() or q in (r.get('shop') or '').lower()
                or q in (r.get('category') or '').lower() or q in (r.get('host') or '').lower()):
            matched_products.append(r)

    def _p_sort(r):
        p = amount(r.get('price_cny'))
        return (p is None, p if p is not None else 1e18, r.get('shop') or '', r.get('item') or '')

    matched_products.sort(key=_p_sort)

    if a.output_format == 'json':
        print(json.dumps(dict(shops=matched_shops[:a.n], products=matched_products[:a.n]), ensure_ascii=False, indent=2))
        return
    if a.output_format == 'csv':
        cols = ['shop', 'host', 'category', 'price_cny', 'status', 'item', 'source', 'last_checked']
        _emit_structured(matched_products[:a.n], 'csv', cols)
        return

    if not matched_shops and not matched_products:
        print(f'没有匹配 {a.q!r} 的店铺或商品。')
        return
    if matched_shops:
        print(f'匹配店铺 {len(matched_shops)} 家（显示前 {min(len(matched_shops), a.n)} 家）：')
        for r in matched_shops[:a.n]:
            owner = r.get('platform') or ('自建/' + (r.get('system') or '未知'))
            print('  %-22s %-14s %-16s ¥%-12s %s' % (
                (r.get('shop') or '')[:22], owner[:14], (r.get('categories') or '')[:16],
                (r.get('price_range') or '-')[:12], (r.get('domain') or '')[:40]))
    if matched_products:
        print(f'\n匹配商品 {len(matched_products)} 条（按人民币升序，显示前 {min(len(matched_products), a.n)} 条）：')
        for r in matched_products[:a.n]:
            p = '¥' + r['price_cny'] if r.get('price_cny') else '-'
            print('  %-10s %-10s %-14s %-18s %s' % (
                p[:10], (r.get('status') or '-')[:10], (r.get('category') or '-')[:14],
                (r.get('shop') or '')[:18], (r.get('item') or '')[:60]))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('mode', choices=['model', 'site', 'domain', 'find', 'group', 'shop'])
    ap.add_argument('q', help='模型名、域名、店铺或关键词')
    ap.add_argument('--n', type=int, default=30, help='最多显示的条数（site 按家族分别计数，默认 30）')
    ap.add_argument('--all', action='store_true', help='model/group 纳入福利、占位、零价和异常低价')
    billing = ap.add_mutually_exclusive_group()
    billing.add_argument('--call', dest='billing', action='store_const', const='call', help='只看按次计价')
    billing.add_argument('--token', dest='billing', action='store_const', const='token', help='只看按量计价')
    ap.add_argument('--cny', action='store_true', help='只看公开充值价的站，按实付 ¥ 排序')
    ap.add_argument('--model', help='group 模式下按模型名进一步筛选')
    ap.add_argument('--field', choices=['any', 'group', 'model'], default='any',
                    help='group 的关键词匹配位置（分组名、原始模型名或两者，默认两者）')
    ap.add_argument('--alive', action='store_true', help='仅纳入最近探活为 HTTP 2xx/3xx 的站点')
    ap.add_argument('--max-age', type=int, default=None, help='仅纳入最近 N 天内核验/采价的报价')
    ap.add_argument('--channel', help='按渠道类型筛选（如 官转、逆向、号池、AZ、AWS、GCP、特价）')
    ap.add_argument('--category', help='shop 模式下按商品品类筛选（如 Claude、Gemini Ultra、Cursor）')
    ap.add_argument('--in-stock', action='store_true', help='shop 模式下仅看有货商品（status=in_stock）')
    out_fmt = ap.add_mutually_exclusive_group()
    out_fmt.add_argument('--json', dest='output_format', action='store_const', const='json', help='以 JSON 输出')
    out_fmt.add_argument('--csv', dest='output_format', action='store_const', const='csv', help='以 CSV 输出')
    ap.set_defaults(output_format='table')
    a = ap.parse_args()
    if a.n < 0:
        ap.error('--n 需要为非负整数')
    if a.max_age is not None and a.max_age < 0:
        ap.error('--max-age 需要为非负整数')
    {'model': cmd_model, 'site': cmd_site, 'domain': cmd_site, 'find': cmd_find,
     'group': cmd_group, 'shop': cmd_shop}[a.mode](a)


if __name__ == '__main__':
    main()
