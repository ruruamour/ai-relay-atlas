#!/usr/bin/env python3
"""将本地 CSV 打包为带索引的 SQLite 数据库（用于本地加速 query.py 或 Release 分发）。
默认写入 data/.cache/atlas.sqlite（已在 .gitignore 中，不提交入 Git）。
用法: python3 tools/export_sqlite.py [--out data/.cache/atlas.sqlite]
"""
import argparse
import csv
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ALIASES, MODELS, RELAYS, path  # noqa: E402

DEFAULT_OUT = path('data', '.cache', 'atlas.sqlite')
SHOPS = path('data', 'shops', 'shops.csv')
PRODUCTS = path('data', 'shops', 'products.csv')


def _file_sig(p):
    if not os.path.exists(p):
        return ''
    st = os.stat(p)
    return f'{st.st_size}:{int(st.st_mtime)}'


def _load_csv_into(conn, table, csv_path):
    if not os.path.exists(csv_path):
        return 0
    with open(csv_path, encoding='utf-8', newline='') as fh:
        reader = csv.reader(fh)
        cols = next(reader, None)
        if not cols:
            return 0
        col_defs = ', '.join(f'"{c}" TEXT' for c in cols)
        conn.execute(f'CREATE TABLE "{table}" ({col_defs})')
        placeholders = ', '.join('?' for _ in cols)
        sql = f'INSERT INTO "{table}" VALUES ({placeholders})'
        batch, total = [], 0
        for row in reader:
            if len(row) < len(cols):
                row = row + [''] * (len(cols) - len(row))
            elif len(row) > len(cols):
                row = row[:len(cols)]
            batch.append(row)
            if len(batch) >= 5000:
                conn.executemany(sql, batch)
                total += len(batch)
                batch.clear()
        if batch:
            conn.executemany(sql, batch)
            total += len(batch)
        return total


def build_sqlite(out_path=DEFAULT_OUT, root_dir=None):
    base = root_dir or path()
    files = {
        'relays': os.path.join(base, 'data', 'relays', 'relays.csv'),
        'aliases': os.path.join(base, 'data', 'relays', 'aliases.csv'),
        'models': os.path.join(base, 'data', 'relays', 'relay-models.csv'),
        'shops': os.path.join(base, 'data', 'shops', 'shops.csv'),
        'products': os.path.join(base, 'data', 'shops', 'products.csv'),
    }
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    tmp = out_path + '.tmp'
    if os.path.exists(tmp):
        os.remove(tmp)
    conn = sqlite3.connect(tmp)
    try:
        conn.execute('PRAGMA synchronous = OFF')
        conn.execute('PRAGMA journal_mode = OFF')
        conn.execute('CREATE TABLE _meta (k TEXT PRIMARY KEY, v TEXT)')
        counts = {}
        for tbl, fp in files.items():
            counts[tbl] = _load_csv_into(conn, tbl, fp)
            conn.execute('INSERT INTO _meta VALUES (?, ?)', (f'sig:{tbl}', _file_sig(fp)))

        # 查询高频索引
        if counts['relays']:
            conn.execute('CREATE INDEX idx_relays_domain ON relays(domain)')
        if counts['aliases']:
            conn.execute('CREATE INDEX idx_aliases_alias ON aliases(alias)')
        if counts['models']:
            conn.execute('CREATE INDEX idx_models_base ON models(model_base)')
            conn.execute('CREATE INDEX idx_models_domain ON models(domain)')
        if counts['products']:
            conn.execute('CREATE INDEX idx_products_shop ON products(shop)')
            conn.execute('CREATE INDEX idx_products_cat ON products(category)')
        conn.commit()
    finally:
        conn.close()
    os.replace(tmp, out_path)
    return counts


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--out', default=DEFAULT_OUT, help='输出 SQLite 文件路径')
    a = ap.parse_args()
    counts = build_sqlite(a.out)
    mb = os.path.getsize(a.out) / (1024 * 1024)
    print(f'写入 {a.out}（{mb:.2f} MB）：' + ', '.join(f'{k}={v}' for k, v in counts.items()))


if __name__ == '__main__':
    main()
