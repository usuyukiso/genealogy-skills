# familysearch-film-reader

Languages: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Part of [genealogy-skills](../README.md).

Looks through a book on a FamilySearch film (metric books, confession lists, revisions) in your own Chrome, where you are signed in to FamilySearch, without downloading anything, and names the record numbers that mention your village: "births 10; marriages — none; deaths — none". You then open and download those records yourself.

## How to start

Give a link to a frame and say what to look for, for example:

- "Check the 1771 metric book of Ladino for Gorkukhino: https://www.familysearch.org/ark:/61903/3:1:…"

Or directly: `/familysearch-film-reader <link> <village>`.

## What you get

- Record numbers by part (births, marriages, deaths) with the frame of each; the godparents in those records.
- Records of other villages where people of your village are godparents or marriage guarantors (column «Упоминания»; 0 with a note if none).
- A table for the landowner's other villages: record numbers only, as statistics.
- Rows in `sources/_main_docs/metric_books_status.xlsx`: the book's totals and one row per village, record numbers in cell comments, statistics-only cells in grey.
- Ready file names for the records you will download (`1771.02.24_No.10_birth_sel.Gorkukhina…_LadinoVoskresensk`).
- Doubtful records (e.g. a peasant of the same owner with no village named).
- An entry in the review log `internal/checks/reviewed_documents.md`. The website is not changed.

## What you need

- Chrome with the Claude in Chrome extension; signed in to FamilySearch.

The instructions the agent follows are in [SKILL.md](SKILL.md).
