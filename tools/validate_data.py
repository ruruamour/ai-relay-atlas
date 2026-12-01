#!/usr/bin/env python3
"""校验仓库 CSV 与 JSONL 数据的结构完整性、日期格式、引用一致性与隐私/合规要求。
用于 build.sh 与 GitHub Actions CI。
"""
import argparse
import csv
import datetime as dt
import json
import os
import re
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import (  # noqa: E402
    ALIASES, ANNOTATIONS, MODELS, RELAYS, SOURCES,
    has_contact, has_secret, is_non_relay_name, path,
)

ISO_DATE = re.compile(r'^\d{4}-\d{2}-\d{2}$')
CTRL_RX = re.compile(r'[\x00-\x1f\x7f]')


def check_date(value):
    if not value:
        return True
    if not ISO_DATE.fullmatch(value):
        return False
    try:
        dt.date.fromisoformat(value)
        return True
    except ValueError:
        return False


def validate(root_dir=None, *, quick=False):
    base = Path(root_dir) if root_dir else Path(path())
    errors = []

    def read_rows(rel_path):
        p = base / rel_path
        if not p.exists():
            return []
        with p.open(encoding='utf-8', newline='') as fh:
            return list(csv.DictReader(fh))

    relays = read_rows('data/relays/relays.csv')
    relay_domains = set()
    for i, r in enumerate(relays, 2):
        d = r.get('domain', '')
        if not d:
            errors.append(f'relays.csv:{i}: empty domain')
            continue
        if d in relay_domains:
            errors.append(f'relays.csv:{i}: duplicate domain {d}')
        relay_domains.add(d)
        for col, val in r.items():
            if val and CTRL_RX.search(val):
                errors.append(f'relays.csv:{i} ({d}): control/newline char in {col}')
        if has_secret(r.get('name'), r.get('notes'), r.get('version')):
            errors.append(f'relays.csv:{i} ({d}): suspected secret')
        if has_contact(r.get('name'), r.get('notes')):
            errors.append(f'relays.csv:{i} ({d}): personal contact found in name/notes')
        if is_non_relay_name(r.get('name')) and int(r.get('n_models') or 0) == 0:
            errors.append(f'relays.csv:{i} ({d}): non-relay auxiliary service name {r.get("name")!r}')
        if not check_date(r.get('last_checked', '')):
            errors.append(f'relays.csv:{i} ({d}): invalid last_checked {r.get("last_checked")!r}')

    aliases = read_rows('data/relays/aliases.csv')
    for i, r in enumerate(aliases, 2):
        for col, val in r.items():
            if val and CTRL_RX.search(val):
                errors.append(f'aliases.csv:{i}: control/newline char in {col}')
        if relay_domains and r.get('canonical') not in relay_domains:
            errors.append(f'aliases.csv:{i}: orphan canonical {r.get("canonical")!r}')

    for rel_path, date_cols in (
        ('data/relays/reviewed-aliases.csv', ('checked',)),
        ('data/relays/annotations.csv', ('date',)),
        ('data/relays/suspicious.csv', ()),
    ):
        for i, r in enumerate(read_rows(rel_path), 2):
            for col, val in r.items():
                if val and CTRL_RX.search(val):
                    errors.append(f'{rel_path}:{i}: control/newline char in {col}')
                if val and has_secret(val):
                    errors.append(f'{rel_path}:{i}: suspected secret in {col}')
            if rel_path.endswith('annotations.csv') and has_contact(r.get('note')):
                errors.append(f'{rel_path}:{i}: personal contact found in note')
            if rel_path.endswith('suspicious.csv') and relay_domains and r.get('domain') not in relay_domains:
                errors.append(f'{rel_path}:{i}: orphan domain {r.get("domain")!r}')
            for dc in date_cols:
                if not check_date(r.get(dc, '')):
                    errors.append(f'{rel_path}:{i}: invalid date {dc}={r.get(dc)!r}')

    if not quick:
        models_p = base / 'data/relays/relay-models.csv'
        if models_p.exists():
            with models_p.open(encoding='utf-8', newline='') as fh:
                for i, r in enumerate(csv.DictReader(fh), 2):
                    if relay_domains and r.get('domain') not in relay_domains:
                        errors.append(f'relay-models.csv:{i}: orphan domain {r.get("domain")!r}')
                        if len(errors) > 50:
                            break
                    for col in ('model', 'model_base', 'group', 'channel_type'):
                        val = r.get(col, '')
                        if val and CTRL_RX.search(val):
                            errors.append(f'relay-models.csv:{i}: control/newline char in {col}')
                            break
                    if not check_date(r.get('last_checked', '')):
                        errors.append(f'relay-models.csv:{i}: invalid last_checked {r.get("last_checked")!r}')

        for rel_path in ('data/shops/shops.csv', 'data/shops/products.csv'):
            p = base / rel_path
            if not p.exists():
                continue
            with p.open(encoding='utf-8', newline='') as fh:
                for i, r in enumerate(csv.DictReader(fh), 2):
                    for col, val in r.items():
                        if val and CTRL_RX.search(val):
                            errors.append(f'{rel_path}:{i}: control/newline char in {col}')
                            break
                    if not check_date(r.get('last_checked', '')):
                        errors.append(f'{rel_path}:{i}: invalid last_checked {r.get("last_checked")!r}')

        sources_dir = base / 'data/raw/sources'
        if sources_dir.exists():
            jsonl_files = [
                sources_dir / 'daily-candidates.jsonl',
                sources_dir / 'candidate-index.jsonl',
                *(sorted((sources_dir / 'batches').glob('*/directory-review*.jsonl'))
                  if (sources_dir / 'batches').exists() else []),
            ]
            for jp in jsonl_files:
                if not jp.exists():
                    continue
                for ln, line in enumerate(jp.read_text(encoding='utf-8').splitlines(), 1):
                    if not line.strip():
                        continue
                    try:
                        obj = json.loads(line)
                    except json.JSONDecodeError as exc:
                        errors.append(f'{jp.relative_to(base)}:{ln}: invalid JSON ({exc})')
                        continue
                    if not isinstance(obj, dict) or not obj.get('domain'):
                        errors.append(f'{jp.relative_to(base)}:{ln}: missing domain')

    return errors


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root', help='仓库根目录，默认为当前脚本所在仓库')
    ap.add_argument('--quick', action='store_true', help='仅校验主表、别名、标注与可疑线索，跳过大型报价表与索引')
    a = ap.parse_args()
    errors = validate(a.root, quick=a.quick)
    if errors:
        print(f'✗ 数据校验失败（{len(errors)} 项问题）：', file=sys.stderr)
        for e in errors[:30]:
            print('  -', e, file=sys.stderr)
        if len(errors) > 30:
            print(f'  … 另 {len(errors) - 30} 项', file=sys.stderr)
        sys.exit(1)
    print('✓ 数据校验通过（无换行脏数据、个人联系方式、孤儿引用或非法日期）')


if __name__ == '__main__':
    main()
