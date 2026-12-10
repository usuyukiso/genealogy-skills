"""Append rows to sheet «funds_status» of metric_books_status.ods.
usage: python3 -I funds_add.py in.ods out.ods rows.json
rows.json: list of 16-item lists (Год, месяц, Архив, Архив расшифровка, Фонд, Опись, Дело,
Год дела, Описание, Кто просматривал, Опись дела есть?, Что искал, Что нашел, Коммент,
ссылка на HDD, Оцифрован?); numbers as numbers, "" for empty."""
import json, re, sys, zipfile
src, dst, rows_path = sys.argv[1:4]
rows = json.load(open(rows_path, encoding='utf-8'))
with zipfile.ZipFile(src) as z:
    names = z.namelist(); data = {n: z.read(n) for n in names}
s = data['content.xml'].decode('utf-8')
def esc(t): return str(t).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
def cell(v):
    if v == '' or v is None: return '<table:table-cell table:style-name="ce6"/>'
    if isinstance(v, (int, float)):
        return f'<table:table-cell table:style-name="ce6" office:value-type="float" office:value="{v}" calcext:value-type="float"><text:p>{v}</text:p></table:table-cell>'
    return f'<table:table-cell table:style-name="ce6" office:value-type="string" calcext:value-type="string"><text:p>{esc(v)}</text:p></table:table-cell>'
new = ''.join('<table:table-row table:style-name="ro1">' + ''.join(cell(v) for v in r) +
              '<table:table-cell table:number-columns-repeated="1008"/></table:table-row>' for r in rows)
a = s.find('<table:table table:name="funds_status"'); b = s.find('</table:table>', a)
m = list(re.finditer(r'<table:table-row table:style-name="(ro\d+)" table:number-rows-repeated="(\d+)"><table:table-cell table:number-columns-repeated="1024"/></table:table-row>', s[a:b]))
assert m, 'no trailing empty block'
m = m[-1]; n = int(m.group(2)) - len(rows)
tail = f'<table:table-row table:style-name="{m.group(1)}" table:number-rows-repeated="{n}"><table:table-cell table:number-columns-repeated="1024"/></table:table-row>'
s = s[:a + m.start()] + new + tail + s[a + m.end():]
data['content.xml'] = s.encode('utf-8')
with zipfile.ZipFile(dst, 'w') as z:
    z.writestr(zipfile.ZipInfo('mimetype'), data['mimetype'], compress_type=zipfile.ZIP_STORED)
    for nm in names:
        if nm != 'mimetype': z.writestr(nm, data[nm], compress_type=zipfile.ZIP_DEFLATED)
print('added', len(rows))
