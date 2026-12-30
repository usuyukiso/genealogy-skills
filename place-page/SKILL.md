---
name: place-page
description: Create, restructure or extend a settlement (place) page of the family-history MkDocs site in family_tree_github/docs/places/PLC1000-<slug>.md — first paragraph with the guberniya and dated parish, the church parish first as a short list by year, then the administrative division as a list by year (губа/волость/уезд in italics, same division merged into one range) and «Списки населённых мест», a separate section with a table of every mention of the place in documents by year (name as written, source), the compiler's conclusions under their own anchored headings (e.g. an old name of the village), people with their own pages (everyone else goes to the name index), and the places index and menu kept in sync. Use when the user asks to make, fix or tidy a village page (страница деревни, населённого пункта, «на странице Горелика сделай…», «список всех упоминаний по годам», «церковный приход», «как называлась деревня раньше»). Linking a person to a place inside a biography is genealogy-biography, which follows these rules.
---

# Place page

A place page shows, in time order, what the documents say about a settlement: which
church its people went to, which administrative unit it belonged to and under which
names it appears. Model page: `docs/places/PLC1015-gorelik.md` (Горелик).

New place pages are created only when the user asks. IDs: `next_id.py next PLC`
(genealogy-biography scripts); link people and sources by ID.

## Front matter

```yaml
place_id: PLC1015
name: "Горелик"
name_variants: ["Горѣликъ"]           # spellings found in documents
place_type: деревня
guberniya: "Псковская губерния"       # pre-1917; groups the page in the menu
admin_before_1917: "Полянская волость, Опочецкий уезд, Псковская губерния"
admin_as_of: "волость — по заметкам составителя; стан — 1872–77 гг. [B1011]"
parish_before_1917:
  - "1754–1774: Георгиевская церковь пригорода Воронича"
  - "1790: Покровская церковь погоста Поляне"
admin_after_1917: []
people: [P1111, P1066]                # people with pages connected to the place
sources: [A1292, M1000, A1275, …]
```

## Order of sections

1. **First paragraph.** What the place is, the guberniya once in **bold** tied to the year
   of the data («в 1870-х гг. — Опочецкий уезд **Псковской губернии**»), the parish with
   the years it is attested, who of ours lived there. No modern district here (that goes to
   «После революции 1917 года»).
2. **`## Церковный приход`** — right after the first paragraph (user, 2026-11-07: «это
   важный блок»), always its own section before the administrative division. A **short
   list, not a table** (user, 2026-12-30), usually 1–2 churches, one line per church, oldest
   first: `- **1754–1774** — *Георгиевская церковь пригорода Воронича* — исповедные росписи
   [A1048][A1051]`. The years run from the first to the last document naming the church;
   a record that names no church says so and does not extend the range. Longer explanations
   go in one short paragraph under the list. Unknown → «В имеющихся источниках не указан.»
   Facts from the compiler's notes: «по заметкам составителя», no ID. Mirror in
   `parish_before_1917:`.
3. **`## Административное деление`** — first the line «Кратко, по годам; цитаты из
   документов — в разделе [«Упоминания в документах по годам»](#upominaniya).» (left out
   when the page has no mentions section), then
   **`### До революции 1917 года`** — opens with a **list by year**, oldest first, no prose before it (user, 2026-12-30: running text was unreadable):
   `- **1876–1895** — *Вороницкая волость, Опочецкий уезд, Псковская губерния* — метрические
   книги [A1123][A1103]`. The division itself (губа, стан, волость, уезд, губерния) is in
   *italics*; years with the same division are merged into one range; long quotes don't go
   here but into the mentions table (4).
   - The compiler's own map (GeneaBits [W1007]) may be a source for the губа in 1745 and 1763.
   - The official division is the user's to state: don't overwrite it on your own; if
     unknown, write only what documents say and ask.
   - The «Списки населённых мест» row (quoted table with neighbouring entries, scan link) and
     the 1895 dictionary go under their own heading `#### Деревня в 1872–77 и 1895 гг.`
   - Conflicting divisions: one short summary paragraph under the list («Ильинскую губу
     называют …; Богородицкую — только …»).
4. **`### После революции 1917 года`** — the same list format: later divisions, modern
   district; a Familio card is linked directly
   («[карточка Familio](https://familio.org/settlements/…)»), with no `W` page. Never link
   nashipredki.com.
5. **`## Упоминания в документах по годам {#upominaniya}`** — its own section after the
   whole division (user, 2026-12-30), opening with «Как деревня названа в каждом документе
   и кто в ней записан.» Table `| Год | Как записано в документе | Источник |`, one row per
   document (the 1872–77 list included), quoting how the place is named, so that name
   changes and conflicting divisions are visible. No «Губа» or «Уезд» column: the division
   the document itself names (heading or text) stays in the quote, in **bold**; one that
   only follows from it («той же губы», что …) is explained in the same cell. Names on maps
   in the nominative, as written. No documents → no section.
6. **Conclusions of the compiler** — right after the table, each under its own `###`
   heading with an anchor, e.g.
   `### Горелик и Пентехово (вывод составителя) {#gorelik-pentekhovo}`, stating the
   evidence (documents, map) and labelled as the compiler's view («составитель считает…»,
   «возможно…»). Source pages link to the anchor: «Доводы составителя — на странице
   Горелика».
7. **`## Люди`** — `### Персоны с отдельной страницей` (one line each: connection, years,
   sources). **No table of other residents** (user, 2026-12-30: these are mostly chance
   people, the name index is enough). If there are such people, one line without a heading:
   «Другие жители и связанные люди — см. [Указатель имён](../people/index.md).» The people
   themselves go into `docs/people/index.md` with the village, years and sources (link the
   village by its PLC ID when there is no biography to link); a household may share one
   entry under its head. Before removing an old table, check that everyone in it is in the
   index. The number next to a village in the menu counts only `people:`.
8. **`## Источники`** — list of IDs, plus the Familio link.

## Rules

- **Only documents are facts.** Identifications (this village under another name),
  readings of a map, background knowledge — «по мнению составителя», «по-видимому», or a
  source. Disputed points also go to `research_open_questions.md`; they are not put into
  «Генеалогические загадки» unless the user asks.
- **Check the neighbours — do it yourself, don't leave it to the user.** Scribes walked
  village by village, so the order of entries is evidence. When a village is unread,
  doubtful, renamed or has a double («Шесниково, Печохново тож», a second «Печохново,
  Шевырево тож»), compare its neighbours in the book with its neighbours in the
  «Списки населённых мест» 1872–77 [B1011] (numbers go along a river or road), on the
  1786 map [M1000] and in the other censuses (1709, 1711, 1719, 1745, 1763). Same
  neighbours in different years → same place. Example: in 1719 an entry read as «Лесково
  [?]» stood between Гузарево and Шемелево; in 1872–77 Печехново is № 7146 between
  Гузарево (7145) and Щемелево (7147) — the entry was Печохново (A1294). Write the
  result as a short sentence with the numbers and sources («В 1872–77 гг. … тоже стоит
  рядом с Гузаревым (№ 7145, 7146) [B1011]»), marked as the compiler's conclusion if it
  identifies the place.
- **Quote names as written** in the documents (old spelling in quotes); the page's own
  text uses the modern name.
- When a source page is created about this place, add it to the mentions table, to
  `sources:` and to «Источники».

## Keep in sync

- `docs/places/index.md`: the row «| [PLC…] | <уезд, волость/стан (год)> | <сейчас> |
  <персоны> |» under the right guberniya heading.
- `mkdocs.yml` → «Места» → the guberniya group (Псковская first, others alphabetically),
  alphabetical within it — only for a new page.
- People pages: `places:` and the first mention linked; the place page lists them back.
- Scheme «Деревни и приходы» (`docs/schemes/villages-parishes-tree.html`, `ROWS`, and the
  table «Приходы по деревням» in `villages-parishes.md` — same years in both). **Where a
  village's line starts** (user, 2026-12-27): at the earliest date known for our people
  there, i.e. the birth year by age — document year minus age. 50 years old in 1709 → the
  line starts about 1659, although the first record of the village is later. Take the
  smallest such year among our people in all documents of the village; no age given → the
  year of the first document that names them. Use the exact year, no rounding (the scale
  takes any year). Years before the first document are hatched (`"e"`), and the tooltip
  names the person, the age and the document year. An earlier document without the
  village (grey dot) does not shorten the line. A village our people moved into starts
  with the move, not with their birth. A new source with an age → check the start again.
  **Hatched or solid** (user, 2026-12-27): solid (`"d"`) starts at the first document that
  names the church; everything earlier is hatched, because that the church was the same is
  only our guess (usually the whole 17th century — there are no metric books). Two parts:
  hatched up to that year, solid from it. The document may name the church for the village
  itself (confession list, metric record) **or at the head of the section where the village
  is written** (губа, погост: «Церковь Воскресения Христова что в Теребенской губѣ», 1678 →
  Мышино and Кочаново solid from 1678) — an indirect mention, as in a 19th-century metric
  book, where the church stands at the beginning and is not repeated. Check that the
  section has no second church. A census or revision that names no church does not make the
  line solid. A monastery named as the owner is not a parish. Write such a mention
  everywhere: the source page of the village («**Церковь губы.**», with quote and leaf), the
  place page («Упоминания в документах по годам» and «Церковный приход»), the tooltip — each
  time saying that it is indirect («косвенное указание»).
- `cd family_tree_github && .venv/bin/mkdocs build --strict` — fix every warning.
- Restructuring an existing page: keep all its content and sources; only regroup.
