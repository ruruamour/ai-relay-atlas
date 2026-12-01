#!/usr/bin/env python3
"""从已支持的原始来源归一生成 data/shops/shops.csv 与 data/shops/products.csv。"""
import csv
import json
import os
import sys
from collections import defaultdict
from urllib.parse import urlparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import clean_text  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw')
DATE = '2026-10-16'

SYSTEM_BY_HOST = {
    'ultra.makelove.cloud': '独角数卡', 'gpthub.ciyuanapi.ai': '独角数卡', 'shihuiai.cn': '异次元发卡',
    'shop.aictk.shop': '独角数卡',
    'accharbor.com': '异次元发卡', 'aiaimallss.cn': '异次元发卡', 'aisou.pro': '异次元发卡', 'apiciyuan.top': '异次元发卡',
    'cool.cheggnow.com': '异次元发卡', 'dimosky.com': '异次元发卡', 'douyiner.cn': '异次元发卡', 'gmailsol.com': '异次元发卡',
    'google7676.top': '异次元发卡', 'nikoers.com': '异次元发卡', 'store.codesky.qzz.io': '异次元发卡', 'tehuio.com': '异次元发卡',
    'www.ai-member.icu': '异次元发卡', 'aichongz.cc': '异次元发卡', 'buy.uy': '独角数卡',
    '17fakawang.cn': '其他发卡', 'faka.getmodel.net': '其他发卡', 'kkfaka.xyz': '其他发卡', 'www.aixiamo.com': '其他发卡',
}
PLATFORMS = {  # 宿主 → SaaS 平台
    'pay.ldxp.cn': '链动小铺', 'ldxp.cn': '链动小铺', 'wzyp.cn': '链动小铺',
    'catfk.com': '云猫寄售', 'shuka.cc': '数卡寄售', 'www.16688.com.cn': '16688', '16688.com.cn': '16688',
    'aceyun.cn': 'ACE云寄售', 'www.kufaka.com': '酷发卡', 'kufaka.com': '酷发卡',
    '5188.faka.com.cn': '数卡5188', 'mcy.im': '萌次元', 'yunfakaw.com': '云发卡', 'efaka.top': '易发卡', 'onecdk.com': '卡付',
}
PRODUCT_COLS = ['shop', 'host', 'hosting', 'platform', 'system', 'category', 'item', 'price_cny', 'status',
                'warranty', 'stock', 'source', 'source_url', 'last_checked']
SHOP_COLS = ['shop', 'hosting', 'platform', 'system', 'system_type', 'domain', 'categories', 'price_range',
             'source', 'last_checked', 'notes']


def load_fingerprints(raw_dir=RAW):
    fp = {}
    p = os.path.join(raw_dir, 'shop-fingerprints.json')
    if os.path.exists(p):
        with open(p, encoding='utf-8') as fh:
            data = json.load(fh)
        for h, v in data.items():
            if '购物 - ' in v:
                fp[h] = '购物模板（同源）'
            elif v.startswith('未识别') or v == '不可达':
                continue
            else:
                fp[h] = v
    return fp


FP = load_fingerprints()


def classify(host, fp=None):
    fp_map = FP if fp is None else fp
    if host in PLATFORMS:
        return ('SaaS', PLATFORMS[host], '', '')
    if host in SYSTEM_BY_HOST:
        return ('自建', '', SYSTEM_BY_HOST[host], '开源软件')
    if host in fp_map:
        return ('自建', '', fp_map[host], '指纹识别')
    return ('自建', '', '未知', '未知')


def cat(t):
    t = (t or '').lower()
    if 'ultra' in t:
        return 'Gemini Ultra'
    if 'gemini' in t or 'google ai' in t or 'google one' in t:
        return 'Gemini'
    if 'grok' in t or 'gr0k' in t:
        return 'Grok'
    if 'claude' in t:
        return 'Claude'
    if 'cursor' in t:
        return 'Cursor'
    if 'codex' in t or 'chatgpt' in t or 'gpt' in t:
        return 'ChatGPT'
    if 'kiro' in t:
        return 'Kiro'
    if '邮箱' in t or 'gmail' in t:
        return '邮箱'
    return '其它'


def rd(filename, raw_dir=RAW):
    p = os.path.join(raw_dir, filename)
    if not os.path.exists(p):
        return []
    with open(p, newline='', encoding='utf-8-sig') as fh:
        return list(csv.DictReader(fh))


def normalize(raw_dir=RAW, out_dir=None, date=DATE):
    out_dir = out_dir or os.path.join(ROOT, 'data', 'shops')
    fp = load_fingerprints(raw_dir)
    prod = []
    for r in rd('google-card-offers.csv', raw_dir):
        h = clean_text(r.get('host') or urlparse(r.get('url', '')).netloc)
        prod.append(dict(shop=clean_text(r.get('shop')), host=h, category=cat(r.get('title')),
                         item=clean_text(r.get('title')), price_cny=clean_text(r.get('price')),
                         status=clean_text(r.get('status', '')), warranty='', stock='',
                         source='OpenPrice', source_url=clean_text(r.get('url')), last_checked=date))
    for r in rd('google-ultra-offers.csv', raw_dir):
        prod.append(dict(shop=clean_text(r.get('shop')), host=clean_text(r.get('host')), category='Gemini Ultra',
                         item=clean_text(r.get('title')), price_cny=clean_text(r.get('price')),
                         status=clean_text(r.get('status', '')), warranty='', stock='',
                         source='OpenPrice', source_url=clean_text(r.get('url')), last_checked=date))
    p = os.path.join(raw_dir, 'aihaotan-goods.json')
    if os.path.exists(p):
        for x in json.load(open(p, encoding='utf-8')):
            u = clean_text(x.get('shopUrl') or '')
            prod.append(dict(shop=clean_text(x.get('shopName')), host=urlparse(u).netloc, category=cat(x.get('title')),
                             item=clean_text(x.get('title')), price_cny=clean_text(x.get('price')),
                             status='in_stock', warranty='', stock=clean_text(x.get('stock')),
                             source='AI号探', source_url=u, last_checked=date))
    p = os.path.join(raw_dir, 'openprice-offers.json')
    if os.path.exists(p):
        for x in json.load(open(p, encoding='utf-8')):
            u = clean_text(x.get('url') or '')
            prod.append(dict(shop=clean_text(x.get('shopName')), host=urlparse(u).netloc, category=cat(x.get('title')),
                             item=clean_text(x.get('title')), price_cny=clean_text(x.get('price')),
                             status=clean_text(x.get('status', '')), warranty='', stock='',
                             source='OpenPrice', source_url=u, last_checked=date))
    p = os.path.join(raw_dir, 'shuita-shops.json')
    if os.path.exists(p):
        for x in json.load(open(p, encoding='utf-8')):
            doms = [d for d in (x.get('doms') or []) if d not in ('outlook.com', 'gmx.com', 'mail.com', 'vfemail.net', 'shuita.xyz')]
            if not doms:
                continue
            prod.append(dict(shop=clean_text(x.get('name')), host=clean_text(doms[0]), category='其它',
                             item='（水獭收录店铺，品类见店铺页）', price_cny='', status='', warranty='', stock='',
                             source='水獭比价', source_url='https://shuita.xyz' + clean_text(x['slug']), last_checked=date))

    # dedupe products by (shop, item, price)
    seen, ded = set(), []
    for x in prod:
        k = (x['shop'], x['item'], x['price_cny'])
        if k in seen:
            continue
        seen.add(k)
        hosting, plat, sysn, stype = classify(x['host'], fp)
        x.update(hosting=hosting, platform=plat, system=sysn, system_type=stype)
        ded.append(x)

    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'products.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=PRODUCT_COLS, extrasaction='ignore', lineterminator='\n')
        w.writeheader()
        w.writerows(ded)

    agg = defaultdict(lambda: dict(cats=set(), prices=[], hosts=set(), sources=set()))
    for x in ded:
        a = agg[x['shop']]
        a['cats'].add(x['category'])
        a['hosts'].add(x['host'])
        a['sources'].add(x['source'])
        try:
            a['prices'].append(float(x['price_cny']))
        except (TypeError, ValueError):
            pass

    rows = []
    prio = {'pay.ldxp.cn': 0, 'wzyp.cn': 1, 'ldxp.cn': 2}
    for shop, a in agg.items():
        hs = sorted(a['hosts'], key=lambda x: (0 if x in PLATFORMS or x in SYSTEM_BY_HOST or x in fp else 1,
                                               prio.get(x, 9), x))
        hosting, plat, sysn, stype = next((classify(x, fp) for x in hs), ('', '', '', ''))
        rows.append(dict(
            shop=shop, hosting=hosting, platform=plat, system=sysn, system_type=stype,
            domain=';'.join(sorted(a['hosts'])), categories='/'.join(sorted(a['cats'])),
            price_range=('%g-%g' % (min(a['prices']), max(a['prices']))) if a['prices'] else '',
            source='/'.join(sorted(a['sources'])), last_checked=date,
            notes=('未识别发卡系统' if (hosting == '自建' and sysn == '未知') else ''),
        ))
    rows.sort(key=lambda r: r['shop'] or '')
    with open(os.path.join(out_dir, 'shops.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=SHOP_COLS, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    return len(ded), len(rows)


def main():
    n_prod, n_shop = normalize()
    print('products', n_prod)
    print('shops', n_shop)


if __name__ == '__main__':
    main()
