# chronology-fill

Languages: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Part of the [genealogy-skills](../README.md) set.

Fills the family timeline — sheet `chronology` of `people_all.xlsx`, one row per life event of one person — from the person's website page and its source pages. Each row gets the code of its source and a direct link to that page on the site; the whole sheet is sorted by date, then by person.

## How to start

Describe the task in Claude Code, for example:

- "Enter Yegor Pocherevin into the chronology."
- "Sort the chronology and add links to the site."

Or start it directly: `/chronology-fill <person>`.

## What you get

- New rows for the events missing from the sheet, filled light green so you can review them.
- Column R — the source code (`[A1011]`), column S — the link to the source page on the site.
- Rows that disagree with the documents are **not changed and not deleted**: column R gets a yellow note with what the site says, and you decide.
- The sheet sorted by date, then by person; a backup copy of the file before every change.

## What it needs

- Python 3 with openpyxl (the macOS system `/usr/bin/python3` has it).
- The website in `family_tree_github/docs` (person pages with a «Хронология» table).

The instructions the agent follows are in [SKILL.md](SKILL.md).
