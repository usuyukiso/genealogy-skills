#!/usr/bin/env python3
"""Check every file of one or more folders under sources/ against the places where a
processed document must be registered, and print one line per file.

usage: /usr/bin/python3 triage_check.py <folder> [<folder> ...] [--root BIO_ROOT]

Columns of the report:
  SITE  site pages (family_tree_github/docs) that mention the file name (without
        extension) or, failing that, the delo cipher found in the file name;
  CHR   rows of sheet «chronology» (people_all.xlsx) whose text, links or comments
        contain the file name;
  PA    rows of sheets «people_all» / «people_all_orig» with the same delo cipher;
  REV   lines of internal/checks/reviewed_documents.md with the file name or the cipher;
  FUND  rows of sheet «funds_status» (metric_books_status.xlsx) with the same
        fond-opis-delo.
The cipher is read from the file name: «39-1-2505», «F.23-2-24», «1133_2_2271»,
«23I-2-9» and the like (first match). A file found nowhere is flagged «!!».
This is a finder, not a verdict: the agent still looks at each document (SKILL.md).
"""
import argparse, os, re, subprocess
import openpyxl

ap = argparse.ArgumentParser()
ap.add_argument('folders', nargs='+')
ap.add_argument('--root', default='.')
a = ap.parse_args()
R = os.path.abspath(a.root)
DOCS = os.path.join(R, 'family_tree_github', 'docs')
REV = os.path.join(R, 'family_tree_github', 'internal', 'checks', 'reviewed_documents.md')
PA = os.path.join(R, 'sources', '_main_docs', 'people_all.xlsx')
MBS = os.path.join(R, 'sources', '_main_docs', 'metric_books_status.xlsx')

CIPHER = re.compile(r'(?<![\d.])(\d{1,4}[IР]?)[-_](\d{1,3})[-_](\d{1,5})(?![\d])')


def cipher(name):
    m = CIPHER.search(name)
    return (m.group(1), m.group(2), m.group(3)) if m else None


def grep_docs(s):
    try:
        out = subprocess.run(['grep', '-rlF', '--include=*.md', '--', s, DOCS],
                             capture_output=True, text=True).stdout
    except Exception:
        return []
    found = {re.match(r'([A-Z]{1,3}\d{4}|[^-]+)', os.path.basename(p)).group(1)
             for p in out.split('\n') if p}
    if CIPHER.fullmatch(s):               # a cipher: also page file names (…-1133-2-2253-…)
        for dp, dn, fn in os.walk(DOCS):
            for f in fn:
                if f.endswith('.md') and f'-{s.lower()}-' in f.lower():
                    found.add(f.split('-')[0])
    return sorted(found)


wb = openpyxl.load_workbook(PA, read_only=False)
chron = []
for row in wb['chronology'].iter_rows(min_row=3):
    t = ' '.join(str(c.value) for c in row if c.value is not None)
    t += ' '.join(c.hyperlink.target for c in row if c.hyperlink is not None and c.hyperlink.target)
    t += ' '.join(c.comment.text for c in row if c.comment)
    chron.append((row[0].row, t))
pa_ciphers = {}
for sh in ('people_all', 'people_all_orig'):
    if sh in wb.sheetnames:
        for row in wb[sh].iter_rows(min_row=3, values_only=True):
            c = cipher(str(row[3] or '')) if len(row) > 3 else None
            if c:
                pa_ciphers.setdefault(c, set()).add(f'{sh}:{row[0]}:{row[4]}')
funds = set()
if os.path.exists(MBS):
    fs = openpyxl.load_workbook(MBS, read_only=True)['funds_status']
    for row in fs.iter_rows(min_row=3, values_only=True):
        if row[4] is not None and row[6] is not None:
            funds.add((str(row[4]), str(row[5]), str(row[6])))
rev = open(REV, encoding='utf-8').read().splitlines() if os.path.exists(REV) else []


def norm(c):
    return (c[0].rstrip('IР'), c[1], c[2]) if c else None


for folder in a.folders:
    print(f'=== {folder}')
    for dp, dn, fn in sorted(os.walk(folder)):
        for f in sorted(fn):
            if f.startswith('.'):
                continue
            stem = os.path.splitext(f)[0]
            c = cipher(f) or cipher(os.path.basename(dp))
            site = grep_docs(stem) or (grep_docs('-'.join(c)) if c else [])
            chr_rows = [r for r, t in chron if stem in t]
            pa = sorted(pa_ciphers.get(c, set()) | pa_ciphers.get(norm(c), set()))[:4] if c else []
            rv = [i + 1 for i, l in enumerate(rev) if stem in l or (c and '-'.join(c) in l)
                  or (c and re.search(rf'ф\. {norm(c)[0]}\w*,? оп\. {c[1]},? д\. {c[2]}\b', l))
                  or (c and l.startswith('#') and re.search(rf'\bДд?\. [\d, ()–-]*\b{c[2]}\b', l))][:5]
            fund = c is not None and (tuple(norm(c)) in funds or tuple(c) in funds)
            flag = '!!' if not (site or chr_rows or pa or rv or fund) else '  '
            rel = os.path.relpath(os.path.join(dp, f), folder)
            print(f"{flag} {rel}\n     SITE:{','.join(site[:6]) or '-'}  CHR:{','.join(map(str, chr_rows[:6])) or '-'}"
                  f"  PA:{'; '.join(pa) or '-'}  REV:{','.join(map(str, rv)) or '-'}  FUND:{'yes' if fund else '-'}")
