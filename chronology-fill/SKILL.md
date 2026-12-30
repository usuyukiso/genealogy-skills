---
name: chronology-fill
description: Fill sheet «chronology» of sources/_main_docs/people_all.xlsx for one or more people — one row per dated life event (birth, marriage, children, godparent, census, confession list, move, work, death…), taken from the person's site page («Хронология» table) and its source pages — add the site code of each source in column R and a direct link to the site page in column S, mark rows that disagree with the documents yellow without changing or deleting them, and sort the whole sheet by date, then by person. Use when the user asks to enter / внести / дозаполнить a person in the chronology (хронология, chronology табличка), to sort it, to add codes or links to the site, or when the sources-triage skill finds a person folder whose documents are not in the chronology.
---

# Filling the chronology sheet

Sheet `chronology` of `sources/_main_docs/people_all.xlsx` is the family timeline: one
row per event of one person. (Reading such a table for a biography is the
chronology-table skill; this one **writes** it.)

## Columns

A Год · B Месяц (English month name as in the sheet: `June`; or a word already used,
`summer`) · C Число (number; free text like `сент14-окт10` is kept as is) · D Event type
(`рождение`, `свадьба`, `смерть`, `восприемник`, `поручитель`, `исповедная роспись`,
`переезд`, `work`, `military service` … — reuse the words already in the sheet) ·
F Country (`Российская империя`, `РСФСР`, `СССР`, `Россия`) · G Region · H Place ·
I Church / parish / ZAGS · J Звание (status as written: `ссыльнопоселенец`, `крестьянин`) ·
K Кто — **one fixed form for filtering**: modern «Фамилия Имя Отчество» with a full
patronymic, the same in every row of that person whatever the document says, also before
1917 (`Почеревин Егор Дмитриевич`, `Винник Филипп Романович`; not «Филипп Романов», not
«Иоанн»). If the person already has rows, copy their K exactly ·
L ФИО как в документах — **the name as this document writes it, put in the nominative
case**: the document's spelling, surname form, patronymic form and old letters
(`Филиппъ Романовъ Винникъ`, `Почеревинъ Егоръ`), but «Филиппа Романова Винника» →
`Филиппъ Романовъ Винникъ`; two forms in one document → both, `; ` between them
(`Филиппъ Романовъ Винникъ; Филиппъ Романовъ Винниченко`). Empty only when the document does not name the person (say so in O:
«по имени не назван») · O Комментарий (the event in
a few words; a range or «около» goes here) · P Источник (scan file name or Yandex
Archive / forum URL) · Q Комментарий2 (the user's free notes — don't touch) ·
**R Сайт (код источника)** `[A1011]`, several codes in a row `[A1005][A1006]`, or
`заметки составителя` / `сведения составителя` / `ответ архива (у составителя)` ·
**S Ссылка на сайт** — built by the script.

## Rules (decided by the user)

1. **Never delete a row** — not even an empty one or one that contradicts the documents.
   Never change the user's cells of an existing row. Fill only empty R (and S via the script).
2. A row that **disagrees** with the site / documents (other name, other date, other role):
   R = `[code] — на сайте: …` and R yellow. Report the list to the user; they decide.
3. New rows you add are **light green** (A–R) until the user has reviewed them.
4. Sort the **whole sheet by date first, then by person** (column K); rows without a year
   stay at the end in their order. Re-sorting is part of every update.
5. Facts only from documents or from what the site already states with a source. An
   event known only from the compiler's notes gets R `заметки составителя`. No guesses.
6. One row per event per person. An event of a family member (wife's death, child's
   wedding) goes into this person's rows only if the person's page lists it in «Хронология».
7. Do not add the same event twice: before adding, look for an existing row of the person
   with the same year and month (dates may differ by baptism vs birth — say so in R, do
   not add a duplicate).
8. Back up first: `cp -p people_all.xlsx sources/backup/_backup_people_all_<date>.xlsx`
   (a second one the same day: `…<date>b.xlsx`). Stop if `.~lock.people_all.xlsx#` exists —
   ask the user to close the file.

## Steps

1. **Read the sheet** (`/usr/bin/python3` + openpyxl, not `-I`): the rows of the person
   (column K), with row numbers, R/S and links; note how names and event types are written.
2. **Read the person page** `family_tree_github/docs/people/P….md`: its «Хронология» table
   is the list of events with their source codes. For each code open the source page
   for exact date, place, name as written, and the scan file name / URL (`url:` in its
   front matter) for column P.
3. **Compare** row by row: matched rows → annotation (code); disagreeing rows → annotation
   with a note; events missing from the sheet → new rows.
4. Write two JSON files in the scratchpad (formats at the top of the script):
   `add.json` (new events) and `ann.json` (row, who, year, code, note).
5. Run on a copy, check, put back:
   ```bash
   S=<scratchpad>; P=sources/_main_docs/people_all.xlsx
   [ ! -e "sources/_main_docs/.~lock.people_all.xlsx#" ] && cp -p $P $S/in.xlsx &&
   /usr/bin/python3 .claude/skills/chronology-fill/scripts/chronology_update.py $S/in.xlsx $S/out.xlsx --add $S/add.json --annotate $S/ann.json
   ```
   Check with openpyxl: the multiset of old rows is unchanged (none lost), the new rows are
   there, comments and links count did not drop. Then
   `cmp -s $P $S/in.xlsx && [ ! -e …lock… ] && cp $S/out.xlsx $P`.
   Only sorting / links: run without `--add/--annotate`.
6. **Report**: per person, how many rows added (and which), which rows got a yellow note
   and why, codes without a site page. The user then reviews the green rows.

## After

If the person's folder in `sources/` is now complete, say so — the sources-triage skill
moves it to `sources/_people_added/`.
