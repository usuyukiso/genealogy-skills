---
name: sources-triage
description: Tidy the sources/ folder of the family-history project — check each folder of scans and documents (person folders like 1859_pocherevin_egor_dmitriev, archive batches like 2025.11_from_ELENA…, unsigned frames) against the website pages, people_all.xlsx (sheets people_all / people_all_orig / chronology), metric_books_status.xlsx (sheet funds_status) and reviewed_documents.md; print a console table of what is fully processed and can be moved and what is still missing; identify unsigned scans by their look and shooting time; after the user's yes, move folders into sources/_people_added, sources/_places_added/<subfolder> or sources/_checked_negative and fix every path that pointed to them. Use when the user asks to put sources in order / навести порядок в sources / разобрать папку / что можно перенести / какие доки не внесены / определи дело по неподписанным сканам.
---

# Sorting the sources/ folder

The project keeps raw documents in `sources/` (scans, PDFs, photos, notes). A document
is **done** when everything it contains has reached the places below; only then does its
folder move out of the working area. The goal of this skill is that nothing is moved
before it is done, and nothing done stays in the working area.

## 0. Where things go

| Folder | What goes there |
|---|---|
| `sources/_people_added/<year>_<person>/` | person folders (`1859_pocherevin_egor_dmitriev`) whose documents are all on the site **and** in the chronology |
| `sources/_places_added/<all_references\|only_my_references>/<region>/<kind>/` | village / parish material fully entered. `all_references/` — a whole roll / delo; `only_my_references/` — frames of our villages only. Region: `pskov`, `vinniki`, `sakhalin`. Kind: `ispoved`, `metric`, `revision`, `perepis` (pskov), `krest_bank` (vinniki — Peasant Land Bank delos). E.g. `_places_added/all_references/pskov/ispoved/`, `_places_added/only_my_references/vinniki/krest_bank/`. Look at `ls -R sources/_places_added` first (the user may add subfolders); ask before inventing a new one |
| `sources/_checked_negative/<name>/` | material that was reviewed and has **none of our people** (negative results). Give the folder a name that says what it is, e.g. `1736-1758_ispoved_GAPO_ELENA_vrode_net_moih_dereven` |
| stays where it is | anything not read through, not identified, or with open questions (e.g. `TODO/`, «глянул по диагонали») |

Never delete a file. Moving is the only change to `sources/`; renaming a folder is allowed
when the new name says more (an identified delo, see § 4) — tell the user.

## 1. What «done» means

For a **person folder**, every document in it:
1. has a site page (source page `A…/D…/F…/B…` in `family_tree_github/docs/sources/`, or a mention on the person page);
2. is in sheet `chronology` of `sources/_main_docs/people_all.xlsx` as an event row of that person, with the site code in column R and the link in column S — the **chronology-fill** skill does this;
3. if it is an archive delo: logged in `family_tree_github/internal/checks/reviewed_documents.md` where possible (personal papers, certificates, letters need no entry).

For **village / parish material** (confession lists, revisions, metric books, censuses):
1. every village of ours in it is digitized in `people_all` (one row per person) — and every other village that was looked at has a row «не оцифровано» (one row per village per document);
2. it has site pages (village record pages, the general delo page) where the user wanted them;
3. the delo is in `reviewed_documents.md` **and** has a row in sheet `funds_status` of `sources/_main_docs/metric_books_status.xlsx` (one row per delo; script below);
4. no open question about it is left in `reviewed_documents.md` («Осталось», «не прочитано», «проверить…») — if there is one, the folder stays.

**Negative results** need only 3 (registry + funds_status) and a clear «наших нет».

## 2. Check

```bash
/usr/bin/python3 .claude/skills/sources-triage/scripts/triage_check.py "sources/<folder>" [...]
```
(run from the project root; the system python has openpyxl; no `-I`, the script imports
nothing from the scanned folders). For every file it shows where its name or its delo
cipher occurs: SITE pages, CHR chronology rows, PA people_all rows, REV registry lines,
FUND funds_status. `!!` = found nowhere.

The script is a finder. Then look yourself:
- open the person page «Хронология» table and the source pages, and compare with the chronology rows (dates, names, events): a file can be on the site under another name (`A1016` cites `…_list.19` while the folder has `…hodaki_to_Shevelevka.jpeg` — report such mismatches);
- read the registry entries for the delo: what was read, what is left;
- read notes (`.docx`) of the folder (`textutil -convert txt -stdout file.docx`) — they often say what was looked at;
- look at photos without a name (thumbnails with `sips -Z 900 … --out <scratchpad>`).

## 3. Report — a table in the console

One table per checked folder, in the user's language, e.g.:

| What lies there | people_all / chronology | Site | Registry | funds_status | Verdict |
|---|---|---|---|---|---|
| `1754_ispoved_39-1-1590…` (4 frames) | ✅ all villages | ✅ A1048, A1317–A1321 | ✅ | ❌ | ✅ can move after a funds_status row |
| `TODO/1740_…2498` | ✅ Мокряне | ✅ A1316 | ✅ «Лескушкино не опознано» | ❌ | ❌ stays |

Verdicts: ✅ can move (say where), ⚠️ can move after … (name the missing step), ❌ stays
(say why). Under the table list concrete discrepancies found on the way (a wrong name in
the chronology, a date that differs from the site) — report, do not fix silently.
Then ask once: «Переносим ✅ и делаем ⚠️?». Do not move before the answer.

## 4. Unsigned scans

Frames called `IMG_2025…`, `unknown/`, `Scan0003`: identify them before deciding.
- Compare **the look** with identified frames of the same batch: copy or original, hand,
  column layout of the form, binding, paper, stamp of leaf numbers.
- Compare **the shooting time** in the file name with the identified frames of the same
  day (frames shot minutes apart are usually the same delo, other leaves).
- Read headers: church / pogost, owner and village names in the household headings, the
  signature at the end of the roll, the leaf stamps. Compare the villages with the notes
  of whoever made the photos (lists like «Утретки 1742: Пачурово, Козырево, Захино…»).
- State the evidence item by item and how sure you are; name what was **not** read.
- Rename the folder to say what it is (`1742_ispoved_GAPO_39-1-2505_Utretki_ll.63-68_dvory31-63`)
  and log the identification in `reviewed_documents.md` under that delo. If it is not
  read through, it stays in `TODO/`.

## 5. Moving

After the user's yes:
1. `mv` the folder (keep its name unless § 4).
2. Fix every path that pointed to it: `grep -rn "<old folder name>" sources.md research_open_questions.md family_tree_github/internal/ .claude/` — and edit with the Edit tool. Site pages (`family_tree_github/docs/`) name only the delo folder and file, never the parent, so they normally need no change — check anyway.
3. In `reviewed_documents.md` add to the delo entry «(YYYY-MM-DD перенесена в `sources/_…/`)».
4. Add missing `funds_status` rows (one per delo) with
   `/usr/bin/python3 .claude/skills/familysearch-film-reader/scripts/funds_status_add.py in.xlsx out.xlsx rows.json`
   on a scratchpad copy; put it back only if the original did not change (`cmp`) and there
   is no `.~lock.metric_books_status.xlsx#`. Columns: Год, месяц (of the review), Архив,
   Архив расшифровка, Фонд, Опись, Дело, Год дела, Описание, Кто просматривал, Опись дела
   есть?, Что искал, Что нашел (site codes), Коммент (leaves, what is left), ссылка на HDD
   (the **new** path), Оцифрован? (`people_all` …).
5. Print the final layout (`ls` of the target folders) and what stayed and why.

## 6. Rules

- Back up a spreadsheet before writing to it: `sources/backup/_backup_<name>_<date>.xlsx`. Keep at most **three** backups per spreadsheet: after making a new one, delete the oldest of that name (user's rule, 2026-12-19). This is the one exception to «never delete».
- If a spreadsheet has a lock file next to it (`.~lock.<name>#`), the user has it open: stop and ask.
- Spreadsheets are `.xlsx` (since 2026-12-16 `metric_books_status` too).
- Never move or publish anything outside `sources/`; this skill does not publish.
- Do not delete rows of any sheet; disagreements are marked and reported.
