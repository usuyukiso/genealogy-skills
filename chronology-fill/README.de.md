# chronology-fill

Sprachen: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Teil der Sammlung [genealogy-skills](../README.de.md).

Füllt die Familienchronik — das Blatt `chronology` in `people_all.xlsx`, eine Zeile je Lebensereignis einer Person — aus der Personenseite der Website und den Seiten ihrer Quellen. Jede Zeile bekommt den Code ihrer Quelle und einen direkten Link auf deren Seite; das ganze Blatt wird nach Datum, dann nach Person sortiert.

## Wie starten

Beschreiben Sie die Aufgabe in Claude Code, zum Beispiel:

- „Trag Jegor Potscherewin in die Chronik ein.“
- „Sortiere die Chronik und setze die Links zur Website.“

Oder direkt: `/chronology-fill <Person>`.

## Was Sie bekommen

- Neue Zeilen für fehlende Ereignisse, hellgrün markiert zur Prüfung.
- Spalte R — der Quellencode (`[A1011]`), Spalte S — der Link zur Quellenseite.
- Zeilen, die den Dokumenten widersprechen, werden **weder geändert noch gelöscht**: Spalte R bekommt einen gelben Vermerk, was die Website sagt; Sie entscheiden.
- Das Blatt nach Datum, dann nach Person sortiert; vor jeder Änderung eine Sicherungskopie.

## Voraussetzungen

- Python 3 mit openpyxl (im System-`/usr/bin/python3` von macOS vorhanden).
- Die Website in `family_tree_github/docs` (Personenseiten mit einer Tabelle «Хронология»).

Die Anweisungen für den Agenten stehen in [SKILL.md](SKILL.md).
