# sources-triage

Languages: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Part of the [genealogy-skills](../README.md) set.

Puts the `sources/` folder in order. It checks every folder of scans and documents against the places where a processed document must be — the website pages, the spreadsheets (`people_all`, `chronology`, `funds_status`) and the review log — shows in a table what is done and what is missing, and, after your yes, moves finished folders out of the working area.

## How to start

Describe the task in Claude Code, for example:

- "Let's tidy up sources: check the person folders and the archive batch."
- "What can be moved, and what hasn't been entered yet?"
- "Can you tell which delo these unsigned scans come from?"

Or start it directly: `/sources-triage <folder>`.

## What you get

- A console table per folder: where each document is (site, spreadsheets, log), and a verdict — can move / can move after … / stays, with the reason.
- Discrepancies found on the way (a wrong name or date in the chronology) — reported, not fixed silently.
- Unsigned frames identified by their look, shooting time, headers and leaf stamps, with the evidence listed.
- After your yes: folders moved to `_people_added`, `_places_added/<subfolder>` or `_checked_negative` (reviewed, none of ours), every path that pointed to them fixed, missing rows added to `funds_status`.

## What it needs

- Python 3 with openpyxl (the macOS system `/usr/bin/python3` has it).
- The project layout: `sources/`, `sources/_main_docs/*.xlsx`, `family_tree_github/docs`, `family_tree_github/internal/checks/reviewed_documents.md`.

The instructions the agent follows are in [SKILL.md](SKILL.md).
