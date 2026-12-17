---
name: familysearch-film-reader
description: Read images of a FamilySearch microfilm (DGS) in the user's logged-in Chrome — metric books, confession lists, revisions — without downloading anything, and report the record numbers that mention given villages, surnames or people (e.g. «births 1, 5, 25; marriages 4; deaths 3, 56»). Use when the user gives a familysearch.org/ark:/61903/3:1:… link and asks to look through / проверить / найти Горькухино (or any village/surname) in that book. The user then opens and downloads the records themselves. A full frame-by-frame index of a book is metric-book-index; this skill only finds the hits.
---

# FamilySearch film reader

Goal: go through one book on a FamilySearch film and give the user a short list of record
numbers by part (рождения / браки / смерти) where the search targets appear, with the frame
number for each. The user downloads the images; Claude downloads nothing.

## 1. Before opening the browser

1. Search targets, in three tiers:
   - **main village** the user named (now e.g. Горькухино) — every record, with its
     **godparents** (восприемники / поручители): who they are and where from; and every
     record elsewhere where a person from the main village is a godparent or поручитель
     (goes into J «Упоминания», § 4 — never left empty);
   - **other villages of the same landowner** (if the main village is a помещичья one —
     e.g. вдова Авдотья Михайлова дочь Лихарева for Горькухино: Хмелище, Бибеево, Антипово…).
     Relatives are likely to turn up there later, but now they are **statistics only**:
     record numbers per part per village, and records where the owner's peasants are
     godparents. The user downloads nothing for them;
   - «а вдруг» — every village of the site's places list
     (`family_tree_github/docs/places/PLC*.md`, Pskov ones for Pskov books).
   Find the owner from the site (place page, source pages) before starting. Keep old
   spellings in mind (Гарькухино / Горькухино / Горьухино), and note records of the owner
   where the village is not named.
2. Check `family_tree_github/internal/checks/reviewed_documents.md` — has this film or
   book been read already?

## 2. Open the film (Claude in Chrome)

Load the chrome tools in one ToolSearch (include `javascript_tool`, `browser_batch`),
`tabs_context_mcp`, then navigate a tab to the user's link. The ark in the link is the
frame (`?i=N` is 0-based: `i=743` = image 744).

**Frame list.** On a `www.familysearch.org` page run:

```js
const r = await fetch('/search/filmdatainfo/image-data',{method:'POST',credentials:'include',
  headers:{'Content-Type':'application/json','Accept':'application/json'},
  body:JSON.stringify({type:'film-data',args:{dgsNum:'<DGS>',state:{i:'<i>',cat:'<cat>'},locale:'en'}})});
const j = await r.json();
const ids = j.images.map(u=>u.match(/3:1:([^/]+)/)[1]);   // ids[k] = image k+1
window.name = JSON.stringify(ids);                        // survives navigation
```

The DGS number is shown above the viewer («Film # 007571015») or comes from the
`image-data` call with `{type:'image-data',args:{imageURL:'https://www.familysearch.org/ark:/61903/3:1:<id>'}}`.
`j.catalogs[].data.film_note[]` whose `digital_film_no` is the DGS gives the archive
cipher (e.g. «Ф. 39-1/4667 (cont.) … 1771») — write it into the log.

**Full-size image.** Navigate the tab to
`https://sg30p0.familysearch.org/service/records/storage/deepzoomcloud/dz/v1/3:1:<id>/dist.jpg`
(about 5400×3900; a cross-origin `fetch` from www fails, so work on that origin). Then
replace the page with a canvas viewer:

```js
const L = JSON.parse(window.name); window.ids = {}; L.forEach((v,i)=>ids[i+1]=v);
document.body.innerHTML = '<canvas id=c></canvas>'; document.body.style.margin = 0;
window.show = async (id,x0,y0,x1,y1) => {            // fractions of the image
  const im = new Image(); im.src = '/service/records/storage/deepzoomcloud/dz/v1/3:1:'+id+'/dist.jpg';
  await im.decode(); const W=innerWidth, H=innerHeight, c=document.getElementById('c');
  c.width=W; c.height=H; const ctx=c.getContext('2d'); ctx.fillStyle='#fff'; ctx.fillRect(0,0,W,H);
  const sx=x0*im.naturalWidth, sy=y0*im.naturalHeight, sw=(x1-x0)*im.naturalWidth, sh=(y1-y0)*im.naturalHeight;
  const s=Math.min(W/sw,H/sh); ctx.filter='contrast(1.3)'; ctx.drawImage(im,sx,sy,sw,sh,0,0,sw*s,sh*s); };
window.pg = (f,side,h) => { const x = side=='L'?[0.17,0.53]:[0.49,0.87];   // page of the spread
  const y = h==1?[0.17,0.56]:[0.53,0.93]; return show(ids[f],x[0],y[0],x[1],y[1]); };
```

A thumbnail grid of 12 frames (`thumb_p200.jpg` in the same folder) shows at once which
pages carry text and where one parish's book ends: a new book starts with a «Доношение»
page and a title «Книга … церкви села …».

## 3. Read

- Per page side: `pg(frame,'L'|'R',1)` + screenshot, then `…,2)` + screenshot — two
  halves at ~0.53 scale are readable for 18th-c. skoropis. Batch 4 such pairs in one
  `browser_batch`.
- On any possible hit (village name, owner's name, surname) zoom: `show(ids[f], x0, y0, x1, y1)`
  over that record only (~0.15 of the height) and read it at ~0.9 scale before reporting.
- Note for each part where it starts and ends, and the total the clerk wrote («итого …»):
  it confirms nothing was skipped.
- A book may continue on another film (card «continued on another roll» near the end):
  say so.
- Stay inside the book the user asked for. Neighbouring books on the same film are other
  parishes or years — look at them only if the user asks.
- Tell the user in a few words what you are doing every few batches; the reading is long.

## 4. Status table `sources/_main_docs/metric_books_status.xlsx`

(Until 2026-12-16 it was `.ods`; the old file is `sources/backup/_backup_metric_books_status_2026-12-16.ods`.)

Sheet `metric_books_status`, one block per parish and year (model: Ладино-Воскресенская
1764–1771, Теребени 1784). Columns: A `Metric`, B `Метрическая книга`, C parish, D uyezd,
E village, F year, G births, H weddings, I deaths, J «Упоминания» (our people as
godparents / mentioned), K comments1, L comments2 (archive cipher from the FamilySearch
catalog), M link to the book's first frame, N–O when checked (`2026`, `Dec`), P «Who checked»
= `Claude` (the script fills it).

- First row `Statistics`: the book's totals (last numbers of each part / the clerk's
  «итого»); J empty.
- J «Упоминания» = records of **other** villages where people of that village are
  godparents (восприемники in births, поручители in weddings) or are otherwise mentioned.
  For the main village this is a separate search: read **every** record of the book
  zoomed in for its godparents and поручители, not only the main village's own records.
  Never leave the main village's J empty: if nothing is found, put 0 (cyan) with a
  comment on what was read (e.g. `рожд. 1–75 и браки 1–19 перечитаны на увеличении:
  жители Горькухина восприемниками в записях других деревень не встречены`), and say
  so if the book records no godparents or no поручители at all (Ладино 1764, 1765).
- Village names as the user confirmed them (Ладино: Хмелище, Биберева, Антипова, Проходова,
  Ровнова, Трушева); a doubtful reading — ask the user, do not guess in the sheet.
- Then **one row per village**: the main village (no fill in E), then each other village of
  the same owner as `дер.Хмелище помещица Лихарева` (grey-white E, like `дер.Зубово помещик
  Бороздин`).
- Count cells: cyan `#00ffff` normally, also for 0; **grey `#cccccc` when there are hits but
  only statistics — no scans** (all owner-village cells). Every non-zero cell gets a
  comment with the record numbers, in the sheet's form: `birth No.11,12,22,49`,
  `wedding No.4`, `death No.6,9`, and `(восприемники)` in J. Do not add «скан не делал» —
  the grey colour already says it. Doubtful records go in a comment too (e.g. on a 0 cell:
  `death No.96 — крестьянин Лихаревой, деревня не названа`).
- If the user already made a row for the year (often Statistics + main village with the
  link), keep its link and replace the rows. If the year has no row yet, the script inserts
  the new block itself next to the nearest year of the same parish, in the parish's order
  (Ладино is descending: 1772 goes right before 1771) — no placeholder row needed.

Edit with `scripts/status_rows.py` (JSON spec described at its top; run with the system
`/usr/bin/python3`, which has openpyxl, without `-I`) on a copy in the scratchpad: copy the
.xlsx there, run the script, check the result with openpyxl (rows, numbers, fills, comments),
then put it back over the original only if the original has not changed since the copy
(`cmp`) **and** there is no `.~lock.metric_books_status.xlsx#` next to it — the lock means the user has it open (a save
there would overwrite your rows): stop and ask first. Make the lock check its own `&&`
condition of the copy command, not a separate `ls`. Tell the user what was unclear.

**Sheet `funds_status`** of the same file — the registry of reviewed delos: add one row per
delo (Год, месяц of the review, Архив, Архив расшифровка, Фонд, Опись, Дело, Год дела,
Описание, Кто просматривал = `Claude (FamilySearch онлайн)`, Опись дела есть?, Что искал,
Что нашел — the file names from step 5, separated by «; », Коммент — DGS, frames and link, ссылка
на HDD — folder once the user has downloaded, Оцифрован? — `metric_books_status`). Script:
`scripts/funds_status_add.py in.xlsx out.xlsx rows.json` (same copy-check-replace routine).
If the delo already has a row (same Архив + Фонд + Опись + Дело), the script replaces it
instead of adding a second one. The md registry
`reviewed_documents.md` is kept too — both, always. And the villages seen go to sheet
`people_all` of `people_all.xlsx`, one «не оцифровано» row per village per document
(scans-to-people-all, § 7).

## 5. File names for the user's downloads

At the end print, in the console, one name per record the user should download (main
village hits; never the statistics-only villages), sorted by type (birth, wedding, death)
and inside by date. Model: the files in `sources/pskov/1760-1782_metric_Ladino_Voskresensk/`.
When the user has downloaded them, put that folder into «ссылка на HDD» (funds_status) and
the log, and take the user's spelling from the downloaded file names (e.g. `sel.Dobrikhi`
for a `???` bit) back into the sheet comments and `reviewed_documents.md`.

```
1770.03.01_No.13_birth_sel.Gorkukhina.Avdotya.dvor.checl.MarkPavlov_upom.sel.Pavlova.YarinaMaseeva_LadinoVoskresensk
```

- `YYYY.MM.DD_No.N_<type>_` — date of the record, its number in the part,
  `birth` / `wedding` / `death`;
- then who: `sel.Gorkukhina` / `der.Khmelishche` (place as written, transliterated),
  the child, the father or mother; for a death the deceased (`vdova.MelaniaEvtihieva`,
  `dvor.chel.zhena.UstinyaRomanova`), then **always the age** as its own part:
  `_36y` (years), `_5ned` (недель), as the record gives it —
  `1781.08.15_No.41_death_sel.Gorkukhina.FedorNazariev_36y_LadinoVoskresensk`,
  `1781.02.06_No.14_death_sel.Gorkukhina.Agrippina.Miron_1y_LadinoVoskresensk`;
- `.` joins what belongs together (place → person, child → father, `husb.Yakov`,
  `dvor.chel` when the record says дворовый человек); `_` separates the parts;
  no spaces; names as one CamelCase word (`TrofimFedorov`);
- each godparent or other mentioned person as `_upom.<Name>` (with its place if from
  another village: `_upom.sel.Pavlova.YarinaMaseeva`); **always the event first (its
  village and people), every `_upom.` after it** — also when our villager is only a
  godparent: `1774.06.16_No.30_birth_der.Khmelishche.Tikhon.SemenIgnatiev_upom.Kholm.kupets.StepanAndreevZakharov_upom.sel.Gorkukhina.vdova.MarfaVasilieva_LadinoVoskresensk`
  (never `…_birth_upom.sel.Gorkukhina…_der.Khmelishche…`);
- a doubtful word gets **one** `?` right after it: `YakovMarkov?`, `der.Ivahnova?`, or the
  read part plus `..?` (`Mar..?`); `???` only for a word not read at all; end `_<Parish>`
  (`_LadinoVoskresensk`); no extension (the user adds it).

Read the godparents on the zoomed record before writing the name. A record of **another
village** — even a half-read one — gets no file name and nothing in «Что нашел»: it is a grey
statistics cell only. Exception: a village of the site's places list («а вдруг», e.g. 1773
wedding No. 3, a bride from Мышина of the same owner as our Мышино) is potentially ours —
give it a file name and an ordinary (cyan) cell, like the main village.
Before saying «деревня не названа», zoom in: a short or superscript-heavy word after
«деревни» may be the name (1771 No. 96: «Хрестов…», misread at first as «крестьянин»);
if it is not our village, it is statistics.

## 6. Report and log

Answer in chat, short:

```
Горькухино: рождения — 10 (кадр 745). Браки — нет. Смерти — нет.
```

then the godparents of those records, one line each for doubtful cases (e.g. a record of the
same owner with the village not named), and a table of the owner's other villages:

```
| Деревня | Рождения | Браки | Смерти |
| Хмелище | 11, 12, 22, 49 (4) | 4 (1) | 6, 9, 22, 49, 72, 90, 95 (7) |
```

Say plainly which parts were read only at ordinary magnification (statistics) and which
records were checked zoomed in (main-village hits). No transcripts in chat unless asked.

Write the review into `family_tree_github/internal/checks/reviewed_documents.md` (internal,
in git, not on the site): film DGS, catalog cipher, frame range of the book, link to the
first frame, what was searched, the main-village hits by part with frame numbers and their
godparents, the owner-villages statistics table, doubtful records, what was not looked at. Add a dated line to the matching item in `research_open_questions.md`
if the book bears on an open question. Do not create site pages — that is genealogy-biography /
source-page, and only when the user asks.

Close the tab when done.
