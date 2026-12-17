#!/usr/bin/env python3
"""Update sheet «chronology» of people_all.xlsx: add event rows, annotate existing rows
with the site code (and a discrepancy note), sort the whole sheet by date then person,
and fill the site-link column. Never deletes a row.

usage: /usr/bin/python3 chronology_update.py <in.xlsx> <out.xlsx> [--add add.json]
                                             [--annotate ann.json] [--docs DOCS_DIR]
                                             [--site-url URL]

add.json: list of events, keys (all optional except who, year):
  {"who": "Почеревин Егор Дмитриевич", "year": 1891, "month": 1, "day": 12,
   "event": "увольнение от каторжных работ", "country": "Российская империя",
   "region": null, "place": "Корсаковский округ", "church": null, "status": "ссыльнопоселенец",
   "name_as_written": "Почеревинъ Егоръ", "comment": "окончательно уволен от каторжных работ",
   "source": "<scan file name or URL>", "code": "[A1011]"}
  month is a number 1–12 (written as the sheet's English month name) or a word already
  used in the sheet ("summer"). New rows are filled light green (#C6EFCE).
ann.json: list of {"row": 193, "who": "...", "year": 1904, "code": "[A1014]",
  "note": "на сайте: 28 января 1904 г., поручитель"} — `who` and `year` must match the row
  (the script stops otherwise; read the sheet again, rows move after every sort).
  The code goes to column R; with a note R reads «code — note» and is filled yellow.
  The row itself is never changed.

Columns: A Год, B Месяц, C Число, D Event type, F Country, G Region, H City/Town/Place,
I Приход/церковь, J Звание, K Кто, L ФИО как в документах, O Комментарий, P Источник,
Q Комментарий2, R Сайт (код источника), S Ссылка на сайт.
Sort: rows with a year first, by (year, month, day, person, old order); rows without a
year keep their order at the end. Links: every [X0000] code in R whose page exists in
DOCS_DIR gets its URL (site_url + path without .md + /) in S, one per line; the first
one is clickable.
"""
import argparse, copy, glob, json, os, re, sys
import openpyxl
from openpyxl.comments import Comment
from openpyxl.styles import PatternFill

NCOL = 36
CODE, LINK = 18, 19
GREEN = PatternFill('solid', fgColor='FFC6EFCE')
YELLOW = PatternFill('solid', fgColor='FFFFFF00')
M = ['', 'January', 'February', 'March', 'April', 'May', 'June', 'July',
     'August', 'September', 'October', 'November', 'December']
MI = {m: i for i, m in enumerate(M) if m}
MI.update({'summer': 7, 'Summer': 7, 'winter': 1, 'spring': 4, 'autumn': 10})

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('dst')
ap.add_argument('--add'); ap.add_argument('--annotate')
ap.add_argument('--docs', default='family_tree_github/docs')
ap.add_argument('--site-url', default='https://usuyukiso.github.io/family-history/')
a = ap.parse_args()

urls = {}
for f in glob.glob(os.path.join(a.docs, '**', '*.md'), recursive=True):
    m = re.match(r'([A-Z]{1,3}\d{4})-', os.path.basename(f))
    if m:
        urls[m.group(1)] = a.site_url + os.path.relpath(f, a.docs)[:-3] + '/'

wb = openpyxl.load_workbook(a.src)
ws = wb['chronology']


def last_row():
    last = 2
    for r in range(3, ws.max_row + 1):
        if any(ws.cell(r, c).value is not None for c in range(1, NCOL + 1)):
            last = r
    return last


def snap(r):
    cells = []
    for c in range(1, NCOL + 1):
        cell = ws.cell(r, c)
        cells.append(dict(
            v=cell.value,
            style=copy.copy(cell._style) if cell.has_style else None,
            hl=cell.hyperlink.target if cell.hyperlink is not None else None,
            cm=(cell.comment.text, cell.comment.author, cell.comment.width, cell.comment.height)
            if cell.comment else None, fill=None))
    return dict(cells=cells, height=ws.row_dimensions[r].height)


end = last_row()
rows = [snap(r) for r in range(3, end + 1)]
for i, row in enumerate(rows):
    row['orig'] = i

# --- annotate existing rows -----------------------------------------------
if a.annotate:
    for n in json.load(open(a.annotate, encoding='utf-8')):
        row = rows[n['row'] - 3]
        who, year = row['cells'][10]['v'], row['cells'][0]['v']
        if who != n['who'] or year != n['year']:
            sys.exit(f"row {n['row']} is {who!r} {year!r}, not {n['who']!r} {n['year']!r}")
        c = row['cells'][CODE - 1]
        c['v'] = n['code'] + (' — ' + n['note'] if n.get('note') else '')
        if n.get('note'):
            c['fill'] = YELLOW

# --- add new rows ---------------------------------------------------------
added = 0
if a.add:
    for i, n in enumerate(json.load(open(a.add, encoding='utf-8'))):
        vals = [None] * NCOL
        mo = n.get('month')
        vals[0] = n['year']
        vals[1] = M[mo] if isinstance(mo, int) and mo else mo
        vals[2] = n.get('day')
        vals[3] = n.get('event')
        vals[5], vals[6], vals[7] = n.get('country'), n.get('region'), n.get('place')
        vals[8], vals[9], vals[10] = n.get('church'), n.get('status'), n['who']
        vals[11], vals[14], vals[15] = n.get('name_as_written'), n.get('comment'), n.get('source')
        vals[CODE - 1] = n.get('code')
        cells = [dict(v=v, style=None, cm=None, fill=GREEN if k < CODE else None,
                      hl=v if k == 15 and isinstance(v, str) and v.startswith('http') else None)
                 for k, v in enumerate(vals)]
        rows.append(dict(cells=cells, height=None, orig=10 ** 6 + i))
        added += 1


def num(x):
    if isinstance(x, (int, float)):
        return int(x)
    m = re.match(r'\D*(\d+)', str(x)) if x is not None else None
    return int(m.group(1)) if m else 0


def key(row):
    v = [c['v'] for c in row['cells']]
    y = v[0] if isinstance(v[0], (int, float)) else (num(v[0]) or None)
    mo = v[1]
    mo = MI.get(mo, mo if isinstance(mo, int) else 0) if mo is not None else 0
    return (0 if y else 1, y or 0, mo, num(v[2]), str(v[10] or ''), row['orig'])


rows.sort(key=key)

# --- rewrite ----------------------------------------------------------------
new_end = 2 + len(rows)
for r in range(3, max(end, new_end) + 1):
    for c in range(1, NCOL + 1):
        cell = ws.cell(r, c)
        cell.value = None; cell.hyperlink = None; cell.comment = None; cell.style = 'Normal'
    ws.row_dimensions[r].height = None
missing = set()
for i, row in enumerate(rows):
    r = 3 + i
    for c, d in enumerate(row['cells'], start=1):
        if c == LINK:
            continue                      # rebuilt below
        cell = ws.cell(r, c)
        cell.value = d['v']
        if d['style'] is not None:
            cell._style = copy.copy(d['style'])
        if d.get('fill') is not None:
            cell.fill = d['fill']
        if d['hl']:
            cell.hyperlink = d['hl']
        if d['cm']:
            t, au, w, h = d['cm']
            cm = Comment(t, au or '')
            if w: cm.width = w
            if h: cm.height = h
            cell.comment = cm
    if row['height'] is not None:
        ws.row_dimensions[r].height = row['height']
    codes = re.findall(r'\[([A-Z]{1,3}\d{4})\]', str(ws.cell(r, CODE).value or ''))
    links = [urls[c] for c in codes if c in urls]
    missing |= {c for c in codes if c not in urls}
    if links:
        cell = ws.cell(r, LINK)
        cell.value = '\n'.join(links)
        cell.hyperlink = links[0]
        cell.style = 'Hyperlink'
        if ws.cell(r, CODE).fill.fill_type == 'solid' and \
                ws.cell(r, CODE).fill.fgColor.rgb == GREEN.fgColor.rgb:
            cell.fill = GREEN

for col, title in ((CODE, 'Сайт (код источника)'), (LINK, 'Ссылка на сайт')):
    h = ws.cell(2, col)
    h.value = title
    h._style = copy.copy(ws.cell(2, 17)._style)

wb.save(a.dst)
print(f'rows: {end - 2} old + {added} new = {len(rows)}; sorted; links filled')
if missing:
    print('codes without a site page:', ', '.join(sorted(missing)))
