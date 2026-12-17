#!/usr/bin/env python3
"""Replace the rows of one parish and year in sources/_main_docs/metric_books_status.xlsx
(sheet «metric_books_status») with new rows built from a JSON spec.

usage: python3 status_rows.py <in.xlsx> <out.xlsx> <spec.json>

spec = {
  "parish": "Ладино-Воскресенская",   # column C, exactly as in the sheet
  "uyezd": "Новоржевский",            # column D
  "year": 1771,
  "link": "https://www.familysearch.org/ark:/61903/3:1:...?i=743&cat=...&lang=en",
  "checked": [2026, "Dec"],           # columns N, O
  "who": "Claude",                     # column P «Who checked» (default Claude)
  "rows": [                            # in order; first is usually Statistics
    {"village": "Statistics", "births": [55], "weddings": [15], "deaths": [103],
     "mentions": null, "c1": "кадры 743–751", "c2": "Ф. 39, оп. 1, д. 4667 …"},
    {"village": "дер.Горькухина", "main": true, "births": [1, "birth No.10"], ...},
    {"village": "дер.Хмелище помещица Лихарева", "births": [4, "birth No.11,12", true], ...}
  ]
}
A count is [value] or [value, comment] or [value, comment, grey]; null leaves the cell empty.
grey=true and value>0 → grey cell (#cccccc): only statistics, no scans; otherwise cyan
(#00ffff). Comments get the sheet's «======» last line. Village cell E: no fill for the
main village, grey-white (#f7f7f7) for the others; year F light blue (#cfe2f3).
The rows already in the sheet with this parish+year are removed; new rows go where
the first of them was. If the year has no rows yet, the new block is inserted into the
parish's rows next to the nearest year, keeping the parish's order (descending, as
Ладино 1771, 1770, 1769…, or ascending): e.g. 1772 goes right before the 1771 block.
If the parish has no rows at all, the script stops — add one row by hand first.
Fonts and borders are copied from the parish's existing first row.
"""
import json, os, sys
import openpyxl
from openpyxl.styles import PatternFill
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xlsx_rows import snap, last_row, rewrite, cell_snap

NCOL = 16
CYAN, GREY = PatternFill('solid', fgColor='FF00FFFF'), PatternFill('solid', fgColor='FFCCCCCC')
GREYWHITE, BLUE = PatternFill('solid', fgColor='FFF7F7F7'), PatternFill('solid', fgColor='FFCFE2F3')
NOFILL = PatternFill(fill_type=None)

src, dst, spec_path = sys.argv[1:4]
spec = json.load(open(spec_path, encoding='utf-8'))
wb = openpyxl.load_workbook(src)
ws = wb['metric_books_status']
end = last_row(ws, NCOL)

hits, parish_rows = [], []
for r in range(3, end + 1):
    if ws.cell(r, 3).value == spec['parish']:
        y = ws.cell(r, 6).value
        (hits if y == spec['year'] else parish_rows).append((y, r))
if not hits and not parish_rows:
    sys.exit('no rows for this parish at all — add one by hand first')

donor = snap(ws, (hits or parish_rows)[0][1], NCOL)['cells']
y, mon = spec.get('checked', [2026, 'Dec'])


def count(c, d):
    if c is None:
        return cell_snap(None, d)
    v = c[0]; comment = c[1] if len(c) > 1 else None; grey = len(c) > 2 and c[2]
    txt = comment + '\n======' if comment else None
    return cell_snap(v, d, GREY if grey and v else CYAN, txt)


def row(r):
    d = donor
    cells = [cell_snap('Metric', d[0]), cell_snap('Метрическая книга', d[1]),
             cell_snap(spec['parish'], d[2]), cell_snap(spec['uyezd'], d[3]),
             cell_snap(r['village'], d[4], NOFILL if r.get('main') else GREYWHITE),
             cell_snap(spec['year'], d[5], BLUE),
             count(r.get('births'), d[6]), count(r.get('weddings'), d[7]),
             count(r.get('deaths'), d[8]), count(r.get('mentions'), d[9]),
             cell_snap(r.get('c1'), d[10]), cell_snap(r.get('c2'), d[11]),
             cell_snap(spec['link'], d[12], link=spec['link']),
             cell_snap(y, d[13]), cell_snap(mon, d[14]), cell_snap(spec.get('who', 'Claude'), d[15])]
    return dict(cells=cells, height=None)


new = [row(r) for r in spec['rows']]
if hits:
    drop = {r for _, r in hits}
    pos = min(drop)
    if max(drop) - pos + 1 != len(drop):
        print('note: the old rows were not contiguous; all of them are removed')
    msg = f'replaced {len(drop)} rows with {len(new)}'
else:
    drop = set()
    Y = spec['year']
    years = [p[0] for p in parish_rows if isinstance(p[0], int)]
    descending = years[0] >= years[-1]
    lower = [p for p in parish_rows if isinstance(p[0], int) and p[0] < Y]
    higher = [p for p in parish_rows if isinstance(p[0], int) and p[0] > Y]
    if lower:
        ny = max(p[0] for p in lower); blk = [p[1] for p in parish_rows if p[0] == ny]
        pos = min(blk) if descending else max(blk) + 1
    else:
        ny = min(p[0] for p in higher); blk = [p[1] for p in parish_rows if p[0] == ny]
        pos = max(blk) + 1 if descending else min(blk)
    msg = f'inserted {len(new)} new rows next to {ny} ({"descending" if descending else "ascending"} order)'

tail = [snap(ws, r, NCOL) for r in range(pos, end + 1) if r not in drop]
rewrite(ws, pos, new + tail, NCOL, end)
wb.save(dst)
print(msg)
