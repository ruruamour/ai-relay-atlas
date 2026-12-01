#!/usr/bin/env python3
"""手动触发的候选预核验脚本（只读公开接口与首页，不自动写入主表）。
读取 daily-candidates.jsonl 中尚未核验的候选域名：
  1. 离线比对主表与别名的同根域/同品牌线索；
  2. 只读探活首页（状态码、重定向目标、标题、canonical、tls_ok）；
  3. 扫描公开状态与价格接口（复用 tools/scan.py）；
  4. 若有同品牌/同站名已收录主站，计算实时报价集合的 Jaccard 重合度；
  5. 输出预核草稿 JSONL 与 Markdown 摘要，供维护者人工拍板 add / alias / hold。

用法:
  python3 tools/discover/prereview_candidates.py --out-dir /path/to/output
  python3 tools/discover/prereview_candidates.py --domains a.example.com b.example.com --out-dir /path/to/output
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import (  # noqa: E402
    ALIASES, MODELS, RELAYS, SOURCES, HostThrottle, brand,
    clean_site_name, clean_text, fetch_with_tls, registered,
)
from scan import work as scan_work  # noqa: E402

TITLE_RX = re.compile(r'<title[^>]*>([^<]{1,200})</title>', re.I)
CANON_RX = re.compile(r'<link[^>]+rel=["\']?canonical["\']?[^>]+href=["\']([^"\']+)["\']', re.I)
THROTTLE = HostThrottle(min_interval=0.5)


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def load_reviewed_domains(sources_dir):
    reviewed = set()
    root = Path(sources_dir)
    for p in [*root.glob('directory-review-*.jsonl'), *(root / 'batches').glob('*/directory-review*.jsonl')]:
        for line in p.read_text(encoding='utf-8').splitlines():
            if line.strip():
                d = json.loads(line).get('domain')
                if d:
                    reviewed.add(d.lower())
    return reviewed


def probe_page(domain):
    url = f'https://{domain}/'
    try:
        st, body, tls_ok, final_url = fetch_with_tls(url, timeout=10, max_bytes=150_000, throttle=THROTTLE)
    except Exception as exc:
        return dict(status=None, final_url='', final_host='', title='', canonical='', tls_ok=None, error=type(exc).__name__)
    html = body.decode('utf-8', 'replace')
    m_t = TITLE_RX.search(html)
    m_c = CANON_RX.search(html)
    return dict(
        status=st,
        final_url=final_url,
        final_host=(urlsplit(final_url).hostname or '').lower(),
        title=clean_text(m_t.group(1), 120) if m_t else '',
        canonical=clean_text(m_c.group(1), 200) if m_c else '',
        tls_ok=tls_ok,
        error='',
    )


def suggest_decision(domain, probe, scan_blob, rel_by_root, rel_by_brand, rel_models):
    """基于跳转、同根域、同品牌与报价重合度给出人工复核建议（不自动入库）。"""
    rt, br = registered(domain), brand(domain)
    final_host = probe.get('final_host') or ''
    same_root = [r for r in rel_by_root.get(rt, []) if r['domain'] != domain]
    same_brand = [r for r in rel_by_brand.get(br, []) if registered(r['domain']) != rt]

    # 1. 明确首页重定向到已收录主域
    for r in same_root + same_brand:
        if final_host and final_host == r['domain']:
            return 'alias', r['domain'], f'首页直接重定向至已收录主域 {r["domain"]}'

    scan_items = ((scan_blob or {}).get('pricing') or []) + ((scan_blob or {}).get('plaza') or [])
    scan_mset = {x['model'] for x in scan_items if x.get('model')}
    st = (scan_blob or {}).get('status') or (scan_blob or {}).get('settings') or {}
    scan_name = clean_site_name(st.get('name'))

    # 2. 报价高度重合 + 同品牌/同站名
    for r in same_root + same_brand:
        old_mset = rel_models.get(r['domain'], set())
        jac = jaccard(scan_mset, old_mset)
        if jac >= 0.80 and len(scan_mset) >= 5:
            return 'alias', r['domain'], f'与已收录站 {r["domain"]} 报价模型重合度 {jac:.0%}（待核实页脚/公告确认别名）'
        if scan_name and r.get('name') and scan_name.lower() == r['name'].lower() and len(scan_name) >= 4:
            return 'hold', r['domain'], f'与已收录站 {r["domain"]} 同名（{scan_name}），需人工核实是否同站或独立部署'

    if scan_items:
        return 'add', '', f'命中公开报价接口（{len(scan_items)} 个模型），建议核对官网后合入'
    if probe.get('status') == 200:
        return 'hold', '', '首页 200 但无公开价格接口，需浏览器核实官网多厂商说明与调用主机'
    return 'hold', '', f'首页未返回 200（status={probe.get("status")} err={probe.get("error")}），需复核'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--queue', default=os.path.join(SOURCES, 'daily-candidates.jsonl'))
    ap.add_argument('--domains', nargs='*', help='显式指定待预核域名；省略时从 queue 筛未核验项')
    ap.add_argument('--all', action='store_true', help='对队列全部域名重跑预核')
    ap.add_argument('--out-dir', required=True, help='输出草稿目录（建议放仓库外或 scratch 目录）')
    a = ap.parse_args()

    relays = list(csv.DictReader(open(RELAYS, encoding='utf-8'))) if os.path.exists(RELAYS) else []
    aliases = {r['alias']: r['canonical'] for r in csv.DictReader(open(ALIASES, encoding='utf-8'))} if os.path.exists(ALIASES) else {}
    relay_set = {r['domain'] for r in relays}
    rel_by_root, rel_by_brand = defaultdict(list), defaultdict(list)
    for r in relays:
        rel_by_root[registered(r['domain'])].append(r)
        rel_by_brand[brand(r['domain'])].append(r)
    rel_models = defaultdict(set)
    if os.path.exists(MODELS):
        with open(MODELS, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                rel_models[r['domain']].add(r['model'])

    reviewed = load_reviewed_domains(SOURCES)
    queue_rows = {}
    if os.path.exists(a.queue):
        for line in Path(a.queue).read_text(encoding='utf-8').splitlines():
            if line.strip():
                rec = json.loads(line)
                queue_rows.setdefault(rec['domain'], []).append(rec)

    if a.domains:
        targets = a.domains
    else:
        targets = [d for d in sorted(queue_rows) if a.all or (d not in relay_set and d not in aliases and d not in reviewed)]

    out_dir = Path(a.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    draft_records, scan_results = [], {}
    md_lines = [
        f'# 候选预核验报告（{today}）',
        '',
        f'共预核 **{len(targets)}** 个待审候选域名（只读探测，未写入仓库主表）。',
        '',
        '| 域名 | 建议 | 关联主域 | 首页 | 模型数 | TLS | 站名/标题 | 说明 |',
        '|---|---|---|---|---:|---|---|---|',
    ]

    for dom in targets:
        p = probe_page(dom)
        _, blob = scan_work(dom)
        if blob:
            scan_results[dom] = blob
        decision, canonical, reason = suggest_decision(dom, p, blob, rel_by_root, rel_by_brand, rel_models)
        items = ((blob or {}).get('pricing') or []) + ((blob or {}).get('plaza') or [])
        st = (blob or {}).get('status') or (blob or {}).get('settings') or {}
        name = clean_site_name(st.get('name')) or clean_site_name(p.get('title'), from_title=True) or dom
        listings = [r['listing_page'] for r in queue_rows.get(dom, []) if r.get('listing_page')]
        rec = dict(
            domain=dom, name=name,
            category=('中转站别名' if decision == 'alias' else ('中转站' if decision == 'add' else '待人工复核')),
            decision=decision, checked=today, listing_pages=listings,
            official_pages=[p['final_url']] if p.get('final_url') else [],
            http_status=p.get('status'), note=reason,
        )
        if canonical:
            rec['canonical'] = canonical
        draft_records.append(rec)
        tls_s = '✓' if p.get('tls_ok') is True else ('✗' if p.get('tls_ok') is False else '-')
        md_lines.append(f'| `{dom}` | **{decision}** | {("`" + canonical + "`") if canonical else "-"} | '
                        f'{p.get("status") or p.get("error") or "-"} | {len(items)} | {tls_s} | '
                        f'{name[:28].replace("|", "/")} | {reason.replace("|", "/")} |')

    (out_dir / 'directory-review-draft.jsonl').write_text(
        ''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in draft_records), encoding='utf-8'
    )
    (out_dir / 'prereview-scan.json').write_text(json.dumps(scan_results, ensure_ascii=False, indent=2), encoding='utf-8')
    (out_dir / 'prereview-report.md').write_text('\n'.join(md_lines) + '\n', encoding='utf-8')
    print(f'预核完成：{len(targets)} 个域名；输出见 {out_dir}')


if __name__ == '__main__':
    main()
