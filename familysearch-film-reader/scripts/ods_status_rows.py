#!/usr/bin/env python3
"""Replace the rows of one parish and year in sources/main_docs/metric_books_status.ods
(sheet «metric_books_status») with new rows built from a JSON spec.

usage: python3 -I ods_status_rows.py <in.ods> <out.ods> <spec.json>

spec = {
  "parish": "Ладино-Воскресенская",   # column C, exactly as in the sheet
  "uyezd": "Новоржевский",            # column D
  "year": 1771,
  "link": "https://www.familysearch.org/ark:/61903/3:1:...?i=743&cat=...&lang=en",
  "checked": [2026, "Dec"],           # columns N, O
  "rows": [                            # in order; first is usually Statistics
    {"village": "Statistics", "births": [55], "weddings": [15], "deaths": [103],
     "mentions": null, "c1": "кадры 743–751", "c2": "Ф. 39, оп. 1, д. 4667 …"},
    {"village": "дер.Горькухина", "main": true, "births": [1, "birth No.10"], ...},
    {"village": "дер.Хмелище помещица Лихарева", "births": [4, "birth No.11,12", true], ...}
  ]
}
A count is [value] or [value, comment] or [value, comment, grey]; null leaves the cell empty.
grey=true and value>0 → grey cell (#cccccc, style ce40): only statistics, no scans;
otherwise cyan (#00ffff, ce42). Comments get the sheet's «======» last line.
The rows already in the sheet with this parish+year are removed; new rows go where
the first of them was (or the script stops if there is none — add one by hand first).
"""
import json, re, sys, zipfile

src, dst, spec_path = sys.argv[1:4]
spec = json.load(open(spec_path, encoding='utf-8'))
with zipfile.ZipFile(src) as z:
    names = z.namelist(); data = {n: z.read(n) for n in names}
s = data['content.xml'].decode('utf-8')

def esc(t): return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def strc(style, t):
    return (f'<table:table-cell table:style-name="{style}" office:value-type="string" '
            f'calcext:value-type="string"><text:p>{esc(t)}</text:p></table:table-cell>')
def floatc(style, v, inner=''):
    return (f'<table:table-cell table:style-name="{style}" office:value-type="float" office:value="{v}" '
            f'calcext:value-type="float">{inner}<text:p>{v}</text:p></table:table-cell>')
def ann(text):
    ps = ''.join(f'<text:p text:style-name="P1"><text:span text:style-name="T1">{esc(l)}</text:span></text:p>'
                 for l in text.split('\n') + ['======'])
    return ('<office:annotation draw:style-name="gr1" draw:text-style-name="P2" svg:width="3.9756in" '
            f'svg:height="0.7in"><dc:date>{spec.get("date", "2026-12-10")}T00:00:00</dc:date>{ps}</office:annotation>')
def num(c):
    if c is None: return '<table:table-cell table:style-name="ce38"/>'
    v = c[0]; comment = c[1] if len(c) > 1 else None; grey = len(c) > 2 and c[2]
    return floatc('ce40' if grey and v else 'ce42', v, ann(comment) if comment else '')

link = esc(spec['link'])
LINK = (f'<table:table-cell table:style-name="ce61" office:value-type="string" calcext:value-type="string"><text:p>'
        f'<text:a xlink:href="{link}" xlink:type="simple">{link}</text:a></text:p></table:table-cell>')
y, mon = spec.get('checked', [2026, 'Dec'])

def row(r):
    vstyle = 'ce19' if r.get('main') else 'ce20'
    cells = [strc('ce3', 'Metric'), strc('ce8', 'Метрическая книга'), strc('ce8', spec['parish']),
             strc('ce6', spec['uyezd']), strc(vstyle, r['village']), floatc('ce35', spec['year']),
             num(r.get('births')), num(r.get('weddings')), num(r.get('deaths')), num(r.get('mentions')),
             strc('ce39', r['c1']) if r.get('c1') else '<table:table-cell table:style-name="ce39"/>',
             strc('ce68', r['c2']) if r.get('c2') else '<table:table-cell table:style-name="ce68"/>',
             LINK, floatc('ce39', y), strc('ce6', mon), '<table:table-cell table:number-columns-repeated="1009"/>']
    return '<table:table-row table:style-name="ro4">' + ''.join(cells) + '</table:table-row>'

t0 = s.find('<table:table table:name="metric_books_status"')
t1 = s.find('</table:table>', t0)
spans = []
for m in re.finditer(r'<table:table-row[ >]', s[t0:t1]):
    a = t0 + m.start(); e = s.find('</table:table-row>', a) + len('</table:table-row>')
    body = s[a:e]
    texts = re.findall(r'<text:p>([^<]*)</text:p>', body)
    if len(texts) > 5 and texts[2] == spec['parish'] and texts[5] == str(spec['year']):
        spans.append((a, e))
if not spans: sys.exit('no rows for this parish and year — add one by hand first')
if any(spans[i][0] != spans[i - 1][1] for i in range(1, len(spans))):
    print('note: the old rows were not contiguous; all of them are removed')
new = ''.join(row(r) for r in spec['rows'])
out = s[:spans[0][0]] + new
prev = spans[0][1]
for a, e in spans[1:]:
    out += s[prev:a]; prev = e
out += s[prev:]
data['content.xml'] = out.encode('utf-8')
with zipfile.ZipFile(dst, 'w') as z:
    z.writestr(zipfile.ZipInfo('mimetype'), data['mimetype'], compress_type=zipfile.ZIP_STORED)
    for n in names:
        if n != 'mimetype': z.writestr(n, data[n], compress_type=zipfile.ZIP_DEFLATED)
print(f'replaced {len(spans)} rows with {len(spec["rows"])}')
