import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / 'tools'
sys.path.insert(0, str(TOOLS))
import scan  # noqa: E402


class ScanAndMergeTests(unittest.TestCase):
    def test_topup_cny_conversions(self):
        self.assertEqual(scan.topup_cny({'price': 7.2, 'enable_online_topup': True}), 7.2)
        self.assertIsNone(scan.topup_cny({'price': 7.2, 'enable_online_topup': False}))
        self.assertAlmostEqual(
            scan.topup_cny({'price': 1.0, 'payment_currency_symbol': '$', 'usd_exchange_rate': 7.1}), 7.1
        )
        self.assertIsNone(scan.topup_cny({'price': 1.0, 'currency_type': 'USD'}))
        self.assertIsNone(scan.topup_cny({'price': 1.0, 'currency_type': 'CUSTOM'}))

    def test_parse_newapi_cache_ratio_and_group_spread(self):
        payload = {
            'group_ratio': {'cheap': 0.5, 'official': 1.0, 'free': 0.0},
            'usable_group': {'cheap': '低价', 'official': '官转', 'free': '免费'},
            'data': [
                {
                    'model_name': 'claude-opus-5',
                    'quota_type': 0,
                    'model_ratio': 5.0,
                    'completion_ratio': 5.0,
                    'cache_ratio': 0.1,
                    'enable_groups': ['cheap', 'official', 'free'],
                },
                {
                    'model_name': 'gpt-image-2',
                    'quota_type': 1,
                    'model_price': 0.2,
                    'enable_groups': ['official'],
                },
            ],
        }
        rows = scan.parse_newapi(payload)
        by = {r['model']: r for r in rows}
        self.assertEqual(by['claude-opus-5']['group'], 'cheap')
        self.assertEqual(by['claude-opus-5']['input'], 5.0)
        self.assertEqual(by['claude-opus-5']['output'], 25.0)
        self.assertEqual(by['claude-opus-5']['cache_read'], 0.5)
        self.assertEqual(by['claude-opus-5']['n_groups'], 3)
        self.assertEqual(by['claude-opus-5']['max_input'], 10.0)
        self.assertEqual(by['gpt-image-2']['billing'], 'call')
        self.assertEqual(by['gpt-image-2']['call'], 0.2)

        all_rows = scan.parse_newapi(payload, all_groups=True)
        self.assertEqual(len([r for r in all_rows if r['model'] == 'claude-opus-5']), 3)

    def test_parse_sub2api_cache_and_exclusive_priority(self):
        payload = {
            'data': {
                'groups': [
                    {
                        'name': 'VIP-Exclusive',
                        'rate_multiplier': 0.5,
                        'is_exclusive': True,
                        'models': [{
                            'name': 'gpt-6-sol',
                            'pricing': {'input_price': 1e-6, 'output_price': 4e-6, 'cache_read_price': 1e-7},
                        }],
                    },
                    {
                        'name': '官转分组',
                        'rate_multiplier': 1.0,
                        'is_exclusive': False,
                        'models': [{
                            'name': 'gpt-6-sol',
                            'pricing': {'input_price': 2e-6, 'output_price': 8e-6, 'cache_read_price': 2e-7},
                        }],
                    },
                ]
            }
        }
        rows = scan.parse_sub2api(payload)
        self.assertEqual(len(rows), 1)
        r = rows[0]
        # Non-exclusive group beats exclusive group
        self.assertEqual(r['group'], '官转分组')
        self.assertEqual(r['input'], 2.0)
        self.assertEqual(r['cache_read'], 0.2)
        self.assertEqual(r['n_groups'], 2)

    def test_parse_provider_pricing_token_call_and_cny_meta(self):
        payload = {
            'schema_version': '1.1',
            'success': True,
            'data': {
                'currency': 'CNY',
                'price_unit': 'per_1m_tokens',
                'site_name': '北洛API',
                'models': [
                    {'model_name': 'gpt-6.2-sol', 'group_name': 'GPT 官key', 'input_price': 0.4,
                     'output_price': 2.0, 'cache_input_price': 0.02, 'enabled': True},
                    {'model_name': 'gpt-6.2-sol', 'group_name': 'GPT【特惠组】', 'input_price': 0.078,
                     'output_price': 0.39, 'cache_input_price': 0.0039, 'enabled': True},
                    {'model_name': 'gpt-6.2-sol', 'group_name': '已停用', 'input_price': 0.001,
                     'output_price': 0.002, 'enabled': False},
                    {'model_name': 'nano-banana-2', 'group_name': 'Gemini-生图', 'price_unit': 'per_call',
                     'unit_price': 0.065, 'enabled': True},
                ],
            },
        }
        rows, meta = scan.parse_provider_pricing(payload)
        self.assertEqual(meta['topup_cny'], 1.0)
        self.assertEqual(meta['currency'], 'CNY')
        by = {r['model']: r for r in rows}
        self.assertEqual(by['gpt-6.2-sol']['input'], 0.078)
        self.assertEqual(by['gpt-6.2-sol']['cache_read'], 0.0039)
        self.assertEqual(by['gpt-6.2-sol']['n_groups'], 2)
        self.assertEqual(by['gpt-6.2-sol']['max_input'], 0.4)
        self.assertEqual(by['nano-banana-2']['billing'], 'call')
        self.assertEqual(by['nano-banana-2']['call'], 0.065)

    def test_merge_updates_api_host_and_logs_price_history(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in ('merge.py', 'common.py'):
                dst = root / 'tools' / name
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(TOOLS / name, dst)
            (root / 'data' / 'raw' / 'sources').mkdir(parents=True)
            rel_dir = root / 'data' / 'relays'
            rel_dir.mkdir(parents=True)
            (rel_dir / 'relays.csv').write_text(
                'domain,api_host,name,system,version,topup_cny_per_usd,discovered_via,veridrop_score,n_models,families,aliases,backend_group,http_status,latency_ms,last_checked,tags,notes,fail_streak,tls_ok\n'
                'main.invalid,api.main.invalid,MainRelay,New-API,,1,directory,,2,,, ,200,100,2026-11-01,,,,\n',
                encoding='utf-8',
            )
            (rel_dir / 'relay-models.csv').write_text(
                'domain,model,model_base,billing,input_usd_m,output_usd_m,call_usd,group,group_ratio,model_ratio,source,flag,last_checked,cache_read_usd_m,channel_type,n_groups,max_input_usd_m\n'
                'main.invalid,gpt-6-sol,gpt-6-sol,token,2,8,,default,1,1,newapi:/api/pricing,,2026-11-01,,,,\n'
                'main.invalid,old-model,old-model,token,1,2,,default,1,0.5,newapi:/api/pricing,,2026-11-01,,,,\n',
                encoding='utf-8',
            )
            scan_blob = {
                'api.main.invalid': {
                    'checked': '2026-12-01',
                    'tls_ok': True,
                    'status': {'name': 'MainRelay', 'version': 'v2.0', 'topup_cny': 1.0, 'self_use': False, 'demo': False},
                    'pricing': [
                        {'model': 'gpt-6-sol', 'billing': 'token', 'input': 3.0, 'output': 12.0,
                         'cache_read': 0.3, 'group': '官转', 'group_ratio': 1.0, 'model_ratio': 1.5, 'n_groups': 2, 'max_input': 5.0},
                        {'model': 'claude-opus-5', 'billing': 'token', 'input': 5.0, 'output': 25.0,
                         'group': '逆向', 'group_ratio': 0.5, 'model_ratio': 5.0},
                    ],
                },
                'wechat.invalid': {
                    'checked': '2026-12-01',
                    'status': {'name': '微信服务器', 'version': 'v1', 'self_use': False, 'demo': False},
                },
            }
            scan_path = root / 'scan.json'
            scan_path.write_text(json.dumps(scan_blob), encoding='utf-8')
            res = subprocess.run([sys.executable, str(root / 'tools' / 'merge.py'), str(scan_path), '--via', 'directory'],
                                 cwd=root, capture_output=True, text=True, check=False)
            self.assertEqual(res.returncode, 0, res.stderr)

            with (rel_dir / 'relays.csv').open(encoding='utf-8') as f:
                relays = {r['domain']: r for r in csv.DictReader(f)}
            self.assertIn('main.invalid', relays)
            self.assertNotIn('wechat.invalid', relays)
            self.assertEqual(relays['main.invalid']['tls_ok'], 'Y')

            with (rel_dir / 'relay-models.csv').open(encoding='utf-8') as f:
                models = {r['model']: r for r in csv.DictReader(f)}
            self.assertEqual(models['gpt-6-sol']['cache_read_usd_m'], '0.3')
            self.assertEqual(models['gpt-6-sol']['channel_type'], '官转')
            self.assertEqual(models['claude-opus-5']['channel_type'], '逆向')

            hist_path = rel_dir / 'price-changes' / '2026-12.csv'
            self.assertTrue(hist_path.exists())
            with hist_path.open(encoding='utf-8') as f:
                hist = {(r['model'], r['event']): r for r in csv.DictReader(f)}
            self.assertIn(('gpt-6-sol', 'changed'), hist)
            self.assertEqual(hist[('gpt-6-sol', 'changed')]['old_price'], '2')
            self.assertEqual(hist[('gpt-6-sol', 'changed')]['new_price'], '3')
            self.assertIn(('old-model', 'removed'), hist)
            self.assertIn(('claude-opus-5', 'added'), hist)


if __name__ == '__main__':
    unittest.main()
