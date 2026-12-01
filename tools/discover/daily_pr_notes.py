#!/usr/bin/env python3
"""为每日候选 PR 生成离线复核摘要，自动提示新域名与库内主表/索引的同根域或同品牌关联。
纯离线只读脚本，不访问任何网络。
用法: python3 tools/discover/daily_pr_notes.py --base <旧队列.jsonl> --current <新队列.jsonl> --out <pr-body.md>
"""
import argparse
import csv
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import ALIASES, RELAYS, SOURCES, brand, registered  # noqa: E402

HEADER = (
    '本次仅更新公开目录中的候选域名、候选索引和中英文首页计数。'
    '请复核域名及来源后再合并；这些线索未经站点验证，不会自动加入中转站主表或更新报价。'
)


def _read_jsonl(path):
    if not path or not Path(path).exists():
        return []
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line.strip()]


def build_notes(base_rows, current_rows, relays_path=RELAYS, aliases_path=ALIASES, index_path=None):
    base_keys = {(r['domain'], r['source_site']) for r in base_rows}
    added = [r for r in current_rows if (r['domain'], r['source_site']) not in base_keys]
    if not added:
        return HEADER + '\n'

    index_path = index_path or os.path.join(SOURCES, 'candidate-index.jsonl')
    rel_by_root, rel_by_brand = {}, {}
    if os.path.exists(relays_path):
        with open(relays_path, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                for h in (r.get('domain'), r.get('api_host')):
                    if not h:
                        continue
                    rel_by_root.setdefault(registered(h), []).append(r)
                    rel_by_brand.setdefault(brand(h), []).append(r)

    alias_by_root = {}
    if os.path.exists(aliases_path):
        with open(aliases_path, encoding='utf-8', newline='') as fh:
            for r in csv.DictReader(fh):
                if r.get('alias'):
                    alias_by_root.setdefault(registered(r['alias']), []).append(r)

    cidx_by_root = {}
    if os.path.exists(index_path):
        for r in _read_jsonl(index_path):
            d = r.get('domain')
            if d:
                cidx_by_root.setdefault(registered(d), []).append(r)

    lines = [
        HEADER,
        '',
        f'### 本次新增候选（{len(added)} 条）',
        '',
        '| 域名 | 来源 | 首次发现 | 库内关联提示（离线比对） |',
        '|---|---|---|---|',
    ]
    for r in added:
        d = r['domain']
        rt, br = registered(d), brand(d)
        hints = []
        same_root = [x['domain'] for x in rel_by_root.get(rt, []) if x['domain'] != d]
        if same_root:
            hints.append('同根域主站：`' + '`, `'.join(sorted(set(same_root))[:3]) + '`')
        same_alias = [f"{x['alias']}→{x['canonical']}" for x in alias_by_root.get(rt, []) if x['alias'] != d]
        if same_alias:
            hints.append('同根域别名：`' + '`, `'.join(sorted(set(same_alias))[:2]) + '`')
        same_brand = [x['domain'] for x in rel_by_brand.get(br, []) if registered(x['domain']) != rt]
        if same_brand and len(br) >= 4:
            hints.append('同品牌主站：`' + '`, `'.join(sorted(set(same_brand))[:3]) + '`')
        other_idx = [x['domain'] for x in cidx_by_root.get(rt, []) if x['domain'] != d and not x.get('in_relays')]
        if other_idx and not same_root:
            hints.append('同根域候选：`' + '`, `'.join(sorted(set(other_idx))[:2]) + '`')
        hint_str = '；'.join(hints) if hints else '无直接关联'
        lines.append(f"| `{d}` | `{r['source_site']}` | {r['first_seen']} | {hint_str} |")
    return '\n'.join(lines) + '\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--base', required=True, help='默认分支上的旧 daily-candidates.jsonl')
    ap.add_argument('--current', required=True, help='更新后的 daily-candidates.jsonl')
    ap.add_argument('--out', required=True, help='输出 Markdown 文件路径')
    a = ap.parse_args()
    text = build_notes(_read_jsonl(a.base), _read_jsonl(a.current))
    Path(a.out).write_text(text, encoding='utf-8')


if __name__ == '__main__':
    main()
