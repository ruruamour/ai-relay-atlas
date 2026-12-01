import csv
import datetime as dt
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / 'tools'
sys.path.insert(0, str(TOOLS))
sys.path.insert(0, str(TOOLS / 'discover'))
import daily_pr_notes  # noqa: E402
import detect_substitution  # noqa: E402
import export_sqlite  # noqa: E402
import prereview_candidates  # noqa: E402
import validate_data  # noqa: E402


class ValidateAndToolingTests(unittest.TestCase):
    def test_validate_data_catches_newlines_pii_orphans_and_bad_dates(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            rel = root / 'data' / 'relays'
            rel.mkdir(parents=True)
            (rel / 'relays.csv').write_text(
                'domain,name,version,n_models,last_checked,notes\n'
                'ok.invalid,CleanAPI,v1.0,1,2026-12-01,\n'
                'bad.invalid,Bad 客服QQ:123456,"v2\n",0,2026-99-99,\n'
                'wx.invalid,微信服务器,v1,0,2026-12-01,\n',
                encoding='utf-8',
            )
            (rel / 'relay-models.csv').write_text(
                'domain,model,model_base,last_checked\n'
                'ghost.invalid,gpt-6,gpt-6,2026-12-01\n',
                encoding='utf-8',
            )
            (rel / 'aliases.csv').write_text(
                'alias,canonical,reason,discovered_via\n'
                'a.invalid,missing.invalid,mirror,directory\n',
                encoding='utf-8',
            )
            errs = validate_data.validate(root)
            joined = '\n'.join(errs)
            self.assertIn('personal contact', joined)
            self.assertIn('control/newline', joined)
            self.assertIn('invalid last_checked', joined)
            self.assertIn('non-relay auxiliary', joined)
            self.assertIn('orphan domain', joined)
            self.assertIn('orphan canonical', joined)

    def test_detect_substitution_flags_outlier_and_excludes_orphans(self):
        rows = []
        for i in range(22):
            dom = f's{i}.invalid'
            rows.append(dict(domain=dom, model='claude-opus-5', model_base='claude-opus-5',
                             billing='token', input_usd_m='5', group='default', flag=''))
            rows.append(dict(domain=dom, model='gpt-6-sol', model_base='gpt-6-sol',
                             billing='token', input_usd_m='2', group='default', flag=''))
        # Suspicious site < 10% median on 2 flagships
        rows.append(dict(domain='cheap.invalid', model='claude-opus-5', model_base='claude-opus-5',
                         billing='token', input_usd_m='0.1', group='default', flag='low'))
        rows.append(dict(domain='cheap.invalid', model='gpt-6-sol', model_base='gpt-6-sol',
                         billing='token', input_usd_m='0.05', group='default', flag='low'))
        # Orphan suspicious domain not in valid_domains
        rows.append(dict(domain='orphan.invalid', model='claude-opus-5', model_base='claude-opus-5',
                         billing='token', input_usd_m='0.01', group='default', flag='low'))
        rows.append(dict(domain='orphan.invalid', model='gpt-6-sol', model_base='gpt-6-sol',
                         billing='token', input_usd_m='0.01', group='default', flag='low'))
        valid = {f's{i}.invalid' for i in range(22)} | {'cheap.invalid'}
        out, n_med = detect_substitution.detect(rows, valid)
        self.assertEqual(n_med, 2)
        self.assertEqual([r['domain'] for r in out], ['cheap.invalid'])

    def test_daily_pr_notes_and_prereview_suggestions(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            rel_p = root / 'relays.csv'
            al_p = root / 'aliases.csv'
            idx_p = root / 'candidate-index.jsonl'
            rel_p.write_text('domain,api_host,name\nmidalo.ai,,Midalo\naicodewith.com,,AICodeWith\n', encoding='utf-8')
            al_p.write_text('alias,canonical\n', encoding='utf-8')
            idx_p.write_text('', encoding='utf-8')

            notes = daily_pr_notes.build_notes(
                [],
                [
                    {'domain': 'agent.midalo.ai', 'source_site': 'apizhongzhuanzhan.com', 'first_seen': '2026-12-01'},
                    {'domain': 'aicodewith.ai', 'source_site': 'howtok.net', 'first_seen': '2026-12-01'},
                ],
                relays_path=str(rel_p), aliases_path=str(al_p), index_path=str(idx_p),
            )
            self.assertIn('同根域主站：`midalo.ai`', notes)
            self.assertIn('同品牌主站：`aicodewith.com`', notes)

        rel_by_root = {'midalo.ai': [{'domain': 'midalo.ai', 'name': 'Midalo'}]}
        rel_by_brand = {'midalo': [{'domain': 'midalo.ai', 'name': 'Midalo'}]}
        dec, can, _ = prereview_candidates.suggest_decision(
            'agent.midalo.ai', {'status': 200, 'final_host': 'midalo.ai'}, None, rel_by_root, rel_by_brand, {}
        )
        self.assertEqual((dec, can), ('alias', 'midalo.ai'))

        shared_models = {f'm{i}' for i in range(6)}
        dec2, can2, _ = prereview_candidates.suggest_decision(
            'mirror.midalo.ai', {'status': 200, 'final_host': 'mirror.midalo.ai'},
            {'pricing': [{'model': m} for m in shared_models]},
            rel_by_root, rel_by_brand, {'midalo.ai': shared_models},
        )
        self.assertEqual((dec2, can2), ('alias', 'midalo.ai'))

    def test_query_new_filters_json_shop_and_sqlite_cache(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'tools').mkdir()
            for name in ('query.py', 'common.py', 'export_sqlite.py'):
                shutil.copyfile(TOOLS / name, root / 'tools' / name)
            rel_dir = root / 'data' / 'relays'
            shop_dir = root / 'data' / 'shops'
            rel_dir.mkdir(parents=True)
            shop_dir.mkdir(parents=True)
            today = dt.date.today().isoformat()
            old_day = (dt.date.today() - dt.timedelta(days=60)).isoformat()

            (rel_dir / 'relays.csv').write_text(
                'domain,name,topup_cny_per_usd,http_status,last_checked\n'
                f'alive.invalid,AliveAPI,7,200,{today}\n'
                f'dead.invalid,DeadAPI,1,502,{today}\n'
                f'notopup.invalid,SubRelay,,200,{today}\n',
                encoding='utf-8',
            )
            (rel_dir / 'aliases.csv').write_text('alias,canonical,reason\n', encoding='utf-8')
            (rel_dir / 'relay-models.csv').write_text(
                'domain,model,model_base,billing,input_usd_m,output_usd_m,call_usd,group,flag,last_checked,cache_read_usd_m,channel_type\n'
                f'alive.invalid,gpt-6-sol,gpt-6-sol,token,2,8,,官转,,{today},0.2,官转\n'
                f'dead.invalid,gpt-6-sol,gpt-6-sol,token,1,4,,逆向,,{today},,逆向\n'
                f'notopup.invalid,gpt-6-sol,gpt-6-sol,token,1.5,6,,官转,,{old_day},,官转\n',
                encoding='utf-8',
            )
            (shop_dir / 'shops.csv').write_text(
                'shop,hosting,platform,system,system_type,domain,categories,price_range,source,last_checked,notes\n'
                'DemoShop,SaaS,链动小铺,,,pay.ldxp.cn,Claude/Cursor,15-50,OpenPrice,2026-10-16,\n',
                encoding='utf-8',
            )
            (shop_dir / 'products.csv').write_text(
                'shop,host,hosting,platform,system,category,item,price_cny,status,warranty,stock,source,source_url,last_checked\n'
                'DemoShop,pay.ldxp.cn,SaaS,链动小铺,,Claude,Claude Pro 月卡,25,in_stock,,,OpenPrice,https://pay.ldxp.cn/1,2026-10-16\n'
                'DemoShop,pay.ldxp.cn,SaaS,链动小铺,,Cursor,Cursor 缺货,15,out_of_stock,,,OpenPrice,https://pay.ldxp.cn/2,2026-10-16\n',
                encoding='utf-8',
            )

            def run_q(*args):
                r = subprocess.run([sys.executable, '-X', 'utf8', 'tools/query.py', *args],
                                   cwd=root, capture_output=True, text=True, check=False)
                self.assertEqual(r.returncode, 0, r.stderr)
                return r.stdout

            # --alive excludes 502 site; --max-age excludes 60-day-old quote; --channel filters 官转
            data_csv = json.loads(run_q('model', 'gpt-6-sol', '--alive', '--max-age', '30', '--channel', '官转', '--json'))
            self.assertEqual([x['domain'] for x in data_csv], ['alive.invalid'])
            self.assertEqual(data_csv[0]['cache_read_usd_m'], '0.2')

            # --cny prints skipped-topup notice
            cny_out = run_q('model', 'gpt-6-sol', '--cny')
            self.assertIn('未公开有效充值价', cny_out)

            # shop subcommand + --in-stock + --json
            shop_res = json.loads(run_q('shop', 'DemoShop', '--in-stock', '--json'))
            self.assertEqual(len(shop_res['shops']), 1)
            self.assertEqual(len(shop_res['products']), 1)
            self.assertEqual(shop_res['products'][0]['category'], 'Claude')

            # Build SQLite cache and verify identical query result via SQLite path
            cache_path = root / 'data' / '.cache' / 'atlas.sqlite'
            export_sqlite.build_sqlite(str(cache_path), root_dir=str(root))
            self.assertTrue(cache_path.exists())
            data_sql = json.loads(run_q('model', 'gpt-6-sol', '--alive', '--max-age', '30', '--channel', '官转', '--json'))
            self.assertEqual(data_sql, data_csv)


if __name__ == '__main__':
    unittest.main()
