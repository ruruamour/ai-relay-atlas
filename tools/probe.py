#!/usr/bin/env python3
"""探活：访问每个主域名首页，记录 http_status / latency_ms / fail_streak / tls_ok，缺名称时用清洗后的网页标题补。
用法: python3 tools/probe.py [--workers 32] [--only /path/to/domains.txt] [--strict-tls]
"""
import argparse
import concurrent.futures as cf
import datetime
import html
import os
import re
import sys
import time
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    HostThrottle, RELAY_COLS, RELAYS, clean_site_name, fetch_with_tls,
    read_csv, write_csv,
)

TITLE = re.compile(r'<title[^>]*>([^<]{1,200})</title>', re.I)
THROTTLE = HostThrottle(min_interval=0.4)


def probe(d, *, strict_tls=False):
    for scheme in ('https', 'http'):
        t0 = time.monotonic()
        try:
            st, raw, tls_ok, _ = fetch_with_tls(
                '%s://%s/' % (scheme, d), timeout=8, max_bytes=65536,
                allow_insecure_fallback=not strict_tls, throttle=THROTTLE,
            )
            body = raw.decode('utf-8', 'replace')
            m = TITLE.search(body)
            title = clean_site_name(html.unescape(m.group(1)), from_title=True) if m else ''
            tls_flag = 'Y' if tls_ok is True else ('N' if tls_ok is False else '')
            return d, st, int((time.monotonic() - t0) * 1000), title, tls_flag
        except urllib.error.HTTPError as e:
            return d, e.code, int((time.monotonic() - t0) * 1000), '', ''
        except Exception:
            continue
    return d, '', '', '', ''


def next_fail_streak(prev, status):
    try:
        code = int(status)
    except (TypeError, ValueError):
        code = None
    if code is not None and 200 <= code < 400:
        return '0'
    try:
        n = int(prev)
    except (TypeError, ValueError):
        n = 0
    return str(n + 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--workers', type=int, default=32)
    ap.add_argument('--only', help='只探活清单文件里的域名（每行一个），其余行保持原值')
    ap.add_argument('--strict-tls', action='store_true', help='禁用无效证书回退，严格校验证书')
    a = ap.parse_args()
    rows = read_csv(RELAYS)
    today = datetime.date.today().isoformat()
    if a.only:
        wanted = {x.strip().lower() for x in open(a.only, encoding='utf-8') if x.strip()}
        targets = [r['domain'] for r in rows if r['domain'].lower() in wanted]
        print('只探活 %d/%d' % (len(targets), len(rows)), file=sys.stderr)
    else:
        targets = [r['domain'] for r in rows]
    res = {}
    with cf.ThreadPoolExecutor(a.workers) as ex:
        for d, st, ms, title, tls_flag in ex.map(lambda dom: probe(dom, strict_tls=a.strict_tls), targets):
            res[d] = (st, ms, title, tls_flag)
    for r in rows:
        if r['domain'] not in res:
            continue
        st, ms, title, tls_flag = res[r['domain']]
        r['http_status'], r['latency_ms'] = st, ms
        r['fail_streak'] = next_fail_streak(r.get('fail_streak'), st)
        if tls_flag:
            r['tls_ok'] = tls_flag
        if title and not r.get('name'):
            r['name'] = title
        r['last_checked'] = max(r.get('last_checked') or '', today)
    write_csv(RELAYS, RELAY_COLS, rows)
    print('probed', len(res), '200:', sum(1 for v in res.values() if v[0] == 200))


if __name__ == '__main__':
    main()
