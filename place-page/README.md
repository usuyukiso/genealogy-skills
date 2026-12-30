# place-page

Languages: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Part of the [genealogy-skills](../README.md) set.

Makes or tidies a village (settlement) page of the family-history website so that it reads in time order: the church parish first as a short list by year, then the administrative division as a list by year (the 18th-century губа, then uyezd and volost, then after 1917), a separate section with a table of every mention of the village in documents by year — how it was named and in which губа — and the compiler's conclusions (for example, an older name of the village) under their own headings that source pages can link to.

## How to start

The skill starts by itself when your request fits it, for example:

- "On the Gorelik page, list all mentions by year."
- "Make a page for the village of Borovovo."
- "Put the church parish first on the Makovitsy page."

Or start it directly: `/place-page <village>`.

## What you get

- A page `docs/places/PLC…-<slug>.md` in a fixed order: first paragraph, church parish, division before and after 1917 by year, mentions by year, conclusions, people with their own pages, sources. Other residents go to the name index; the page only links to it.
- A check of neighbouring villages: the order of entries in censuses compared with the «Списки населённых мест» 1872–77 and the 1786 map — helps to identify an unread or renamed village.
- The places index and the menu kept in sync; the site built in strict mode.

## What it needs

- The MkDocs site `family_tree_github/` and the scripts of [genealogy-biography](../genealogy-biography/README.md) (`next_id.py`).

The instructions the agent follows are in [SKILL.md](SKILL.md).
