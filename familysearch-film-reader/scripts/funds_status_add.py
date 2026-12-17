#!/usr/bin/env python3
"""Add (or update) rows in sheet «funds_status» of sources/_main_docs/metric_books_status.xlsx.

usage: python3 funds_status_add.py <in.xlsx> <out.xlsx> <rows.json>

rows.json: list of 16-item lists (Год, месяц, Архив, Архив расшифровка, Фонд, Опись, Дело,
Год дела, Описание, Кто просматривал, Опись дела есть?, Что искал, Что нашел, Коммент,
ссылка на HDD, Оцифрован?); numbers as numbers, "" or null for empty.
A row whose Архив + Фонд + Опись + Дело already exist in the sheet replaces that row
(one row per delo); the others are appended after the last filled row, with the
fonts/borders of the row above.
"""
import json, os, sys
import openpyxl
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_rows import snap, last_row, rewrite, cell_snap

NCOL = 16
src, dst, rows_path = sys.argv[1:4]
rows = json.load(open(rows_path, encoding='utf-8'))
wb = openpyxl.load_workbook(src)
ws = wb['funds_status']
end = last_row(ws, NCOL)
donor = snap(ws, end, NCOL)['cells']


def k(a, f, o, d):
    return tuple(str(x).strip() for x in (a, f, o, d))


existing = {k(ws.cell(r, 3).value, ws.cell(r, 5).value, ws.cell(r, 6).value, ws.cell(r, 7).value): r
            for r in range(3, end + 1)}
added = updated = 0
appended = []
for vals in rows:
    vals = [None if v == '' else v for v in vals] + [None] * (NCOL - len(vals))
    item = dict(cells=[cell_snap(v, donor[i]) for i, v in enumerate(vals[:NCOL])], height=None)
    key = k(vals[2], vals[4], vals[5], vals[6])
    if key in existing:
        rewrite(ws, existing[key], [item], NCOL, existing[key]); updated += 1
    else:
        appended.append(item); added += 1
if appended:
    rewrite(ws, end + 1, appended, NCOL, end + len(appended))
wb.save(dst)
print(f'added {added}, updated {updated}')
