import csv
import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parents[1] / 'tools'


class DedupeTests(unittest.TestCase):
    def _setup_repo(self, root, relays, models, aliases=(), split=(), annotations=()):
        for name in ('dedupe.py', 'common.py', 'discover/relay_search.py'):
            dst = root / 'tools' / name
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(TOOLS / name, dst)
        raw = root / 'data' / 'raw' / 'sources'
        raw.mkdir(parents=True)
        (raw / 'veridrop-domains.json').write_text('[]', encoding='utf-8')
        (raw / 'github-list-domains.json').write_text('[]', encoding='utf-8')
        (raw / 'wildcard-dns.json').write_text('{}', encoding='utf-8')
        rel_dir = root / 'data' / 'relays'
        rel_dir.mkdir(parents=True)

        def wcsv(name, cols, rows):
            with (rel_dir / name).open('w', encoding='utf-8', newline='') as f:
                w = csv.DictWriter(f, fieldnames=cols, extrasaction='ignore')
                w.writeheader()
                w.writerows(rows)

        wcsv('relays.csv', ['domain', 'name', 'version', 'discovered_via', 'http_status', 'fail_streak', 'tls_ok', 'notes'], relays)
        wcsv('relay-models.csv', ['domain', 'model', 'model_base', 'billing', 'input_usd_m', 'output_usd_m',
                                  'call_usd', 'group', 'group_ratio', 'model_ratio', 'source', 'flag', 'last_checked',
                                  'cache_read_usd_m', 'channel_type', 'n_groups', 'max_input_usd_m'], models)
        wcsv('aliases.csv', ['alias', 'canonical', 'reason', 'discovered_via'], aliases)
        wcsv('reviewed-aliases.csv', ['alias', 'canonical', 'discovered_via', 'checked'], [])
        wcsv('annotations.csv', ['domain', 'tag', 'note', 'source', 'date'], annotations)
        (rel_dir / 'split.txt').write_text('\n'.join(split) + ('\n' if split else ''), encoding='utf-8')

    def _run(self, root):
        res = subprocess.run([sys.executable, str(root / 'tools' / 'dedupe.py')],
                             cwd=root, capture_output=True, text=True, check=False)
        self.assertEqual(res.returncode, 0, res.stderr)
        rel_dir = root / 'data' / 'relays'
        with (rel_dir / 'relays.csv').open(encoding='utf-8') as f:
            relays = {r['domain']: r for r in csv.DictReader(f)}
        with (rel_dir / 'aliases.csv').open(encoding='utf-8') as f:
            aliases = {r['alias']: r for r in csv.DictReader(f)}
        with (rel_dir / 'relay-models.csv').open(encoding='utf-8') as f:
            models = list(csv.DictReader(f))
        summary = json.loads((rel_dir / 'summary.json').read_text(encoding='utf-8'))
        return relays, aliases, models, summary

    def _quotes(self, domain, prefix='m', count=6, price=2.0, group='官转'):
        return [
            dict(domain=domain, model=f'{prefix}-{i}', model_base=f'{prefix}-{i}', billing='token',
                 input_usd_m=str(price + i * 0.1), output_usd_m=str((price + i * 0.1) * 2),
                 group=group, source='newapi:/api/pricing', last_checked='2026-12-01',
                 cache_read_usd_m='0.2', n_groups='2', max_input_usd_m='5')
            for i in range(count)
        ]

    def test_rules_cleaning_guard_split_and_backend_group(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            relays = [
                # Rule 1: same host (api.alpha.com + alpha.com) with identical pricing -> merge (shorter root wins)
                dict(domain='alpha.com', name='Alpha API', version='v1.0\n', discovered_via='directory',
                     http_status='200', fail_streak='0', tls_ok='Y'),
                dict(domain='api.alpha.com', name='Alpha API', discovered_via='directory'),
                # Rule 2: same brand different TLD with identical pricing -> merge (directory equal rank -> shorter/lexicographic)
                dict(domain='beta.ai', name='BetaRelay', discovered_via='directory'),
                dict(domain='beta.com', name='BetaRelay', discovered_via='directory'),
                # Guard: same brand/name but >=10 models with <60% overlap -> MUST NOT merge
                dict(domain='gamma.com', name='GammaHub', discovered_via='directory'),
                dict(domain='gamma.ai', name='GammaHub', discovered_via='directory'),
                # Split: explicitly kept independent despite identical prices
                dict(domain='delta.com', name='DeltaOne', discovered_via='directory'),
                dict(domain='delta.ai', name='DeltaOne', discovered_via='directory'),
                # Cross-brand identical >=5 models -> backend_group (not merged)
                dict(domain='brandx.com', name='BrandX', discovered_via='directory'),
                dict(domain='brandy.net', name='BrandY', discovered_via='directory'),
                # Non-relay wechat server (n_models=0) -> dropped
                dict(domain='wechat.fake.com', name='微信服务器', discovered_via='scan'),
                # PII contact + generic Sub2API title + shutdown notice
                dict(domain='dirty.com', name='网站服务器到期迁移 联系QQ：987654321', version='v2\n', discovered_via='directory'),
                dict(domain='generic.com', name='Sub2API - AI API Gateway', discovered_via='directory'),
            ]
            models = (
                self._quotes('alpha.com', 'gpt-6-sol', 6)
                + self._quotes('api.alpha.com', 'gpt-6-sol', 6)
                + self._quotes('beta.ai', 'claude-opus', 6)
                + self._quotes('beta.com', 'claude-opus', 6)
                + self._quotes('gamma.com', 'setA', 12)
                + self._quotes('gamma.ai', 'setB', 12)
                + self._quotes('delta.com', 'same', 6)
                + self._quotes('delta.ai', 'same', 6)
                + self._quotes('brandx.com', 'shared', 6, group='纯AZ')
                + self._quotes('brandy.net', 'shared', 6, group='纯AZ')
            )
            self._setup_repo(root, relays, models, split=['delta.ai'])
            rel, al, mods, summ = self._run(root)

            # Same-host & same-brand merged
            self.assertIn('api.alpha.com', al)
            self.assertEqual(al['api.alpha.com']['canonical'], 'alpha.com')
            self.assertIn('beta.com', al)
            self.assertEqual(al['beta.com']['canonical'], 'beta.ai')

            # Jaccard guard kept gamma.com & gamma.ai separate
            self.assertIn('gamma.com', rel)
            self.assertIn('gamma.ai', rel)

            # split.txt kept delta.com & delta.ai separate
            self.assertIn('delta.com', rel)
            self.assertIn('delta.ai', rel)

            # Cross-brand identical pricing got same backend_group, not merged
            self.assertTrue(rel['brandx.com']['backend_group'])
            self.assertEqual(rel['brandx.com']['backend_group'], rel['brandy.net']['backend_group'])

            # Non-relay wechat server dropped
            self.assertNotIn('wechat.fake.com', rel)

            # Cleaning & preservation checks
            self.assertEqual(rel['alpha.com']['version'], 'v1.0')
            self.assertEqual(rel['alpha.com']['tls_ok'], 'Y')
            self.assertEqual(rel['alpha.com']['fail_streak'], '0')
            self.assertEqual(rel['generic.com']['name'], '')
            self.assertNotIn('987654321', rel['dirty.com']['name'])
            self.assertIn('迁移/停运', rel['dirty.com']['tags'])

            # Channel type and cache_read preserved
            az_rows = [m for m in mods if m['domain'] == 'brandx.com']
            self.assertTrue(all(m['channel_type'] == 'AZ' for m in az_rows))
            self.assertTrue(all(m['cache_read_usd_m'] == '0.2' for m in az_rows))

            # Second run idempotency
            rel2, al2, mods2, summ2 = self._run(root)
            self.assertEqual(len(rel), len(rel2))
            self.assertEqual(len(al), len(al2))
            self.assertEqual(len(mods), len(mods2))


if __name__ == '__main__':
    unittest.main()
