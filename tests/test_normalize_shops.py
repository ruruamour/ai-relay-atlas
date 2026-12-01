import csv
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'tools'))
import normalize_shops  # noqa: E402


class NormalizeShopsTests(unittest.TestCase):
    def test_classify_and_category(self):
        self.assertEqual(normalize_shops.classify('pay.ldxp.cn', {})[:2], ('SaaS', '链动小铺'))
        self.assertEqual(normalize_shops.classify('ultra.makelove.cloud', {})[:3], ('自建', '', '独角数卡'))
        self.assertEqual(normalize_shops.classify('custom.example', {'custom.example': '易支付'})[:3], ('自建', '', '易支付'))
        self.assertEqual(normalize_shops.classify('unknown.example', {})[:3], ('自建', '', '未知'))

        self.assertEqual(normalize_shops.cat('Google AI Ultra 20x'), 'Gemini Ultra')
        self.assertEqual(normalize_shops.cat('Gemini Pro 成品号'), 'Gemini')
        self.assertEqual(normalize_shops.cat('Claude Max 订阅'), 'Claude')
        self.assertEqual(normalize_shops.cat('Cursor Pro 年付'), 'Cursor')
        self.assertEqual(normalize_shops.cat('ChatGPT Plus'), 'ChatGPT')
        self.assertEqual(normalize_shops.cat('Gmail 成品邮箱'), '邮箱')
        self.assertEqual(normalize_shops.cat('神秘杂项'), '其它')

    def test_normalize_dedupes_and_computes_price_range(self):
        with tempfile.TemporaryDirectory() as td:
            raw = Path(td) / 'raw'
            out = Path(td) / 'out'
            raw.mkdir()
            (raw / 'google-card-offers.csv').write_text(
                'shop,host,title,price,status,url\n'
                'ShopA,pay.ldxp.cn,"Claude Pro\n月卡",25,in_stock,https://pay.ldxp.cn/a\n'
                'ShopA,pay.ldxp.cn,"Claude Pro\n月卡",25,in_stock,https://pay.ldxp.cn/a\n'
                'ShopA,pay.ldxp.cn,Gemini Ultra 账号,120,in_stock,https://pay.ldxp.cn/b\n',
                encoding='utf-8',
            )
            (raw / 'shop-fingerprints.json').write_text(json.dumps({}), encoding='utf-8')
            n_prod, n_shop = normalize_shops.normalize(str(raw), str(out), date='2026-12-01')
            self.assertEqual(n_prod, 2)
            self.assertEqual(n_shop, 1)

            with (out / 'products.csv').open(encoding='utf-8') as f:
                prods = list(csv.DictReader(f))
            self.assertTrue(all('\n' not in p['item'] for p in prods))
            with (out / 'shops.csv').open(encoding='utf-8') as f:
                shops = list(csv.DictReader(f))
            self.assertEqual(shops[0]['platform'], '链动小铺')
            self.assertEqual(shops[0]['price_range'], '25-120')
            self.assertEqual(shops[0]['categories'], 'Claude/Gemini Ultra')


if __name__ == '__main__':
    unittest.main()
