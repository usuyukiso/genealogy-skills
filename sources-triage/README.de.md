# sources-triage

Sprachen: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Teil der Sammlung [genealogy-skills](../README.de.md).

Räumt den Ordner `sources/` auf. Gleicht jeden Ordner mit Scans und Dokumenten mit allen Orten ab, an denen ein bearbeitetes Dokument stehen muss — Seiten der Website, Tabellen (`people_all`, `chronology`, `funds_status`) und das Prüfprotokoll —, zeigt in einer Tabelle, was fertig ist und was fehlt, und verschiebt nach Ihrem Ja fertige Ordner aus dem Arbeitsbereich.

## Wie starten

Beschreiben Sie die Aufgabe in Claude Code, zum Beispiel:

- „Räumen wir sources auf: prüf die Personenordner und die Archivlieferung.“
- „Was kann verschoben werden, und was ist noch nicht eingetragen?“
- „Kannst du am Stil erkennen, aus welcher Akte diese unbeschrifteten Scans stammen?“

Oder direkt: `/sources-triage <Ordner>`.

## Was Sie bekommen

- Eine Tabelle in der Konsole je Ordner: wo jedes Dokument steht (Website, Tabellen, Protokoll), und ein Urteil — verschiebbar / verschiebbar nach … / bleibt, mit Grund.
- Unterwegs gefundene Widersprüche (falscher Name oder falsches Datum in der Chronik) — gemeldet, nicht stillschweigend korrigiert.
- Unbeschriftete Aufnahmen werden nach Aussehen, Aufnahmezeit, Überschriften und Blattstempeln bestimmt, mit aufgezählten Belegen.
- Nach Ihrem Ja: Ordner nach `_people_added`, `_places_added/<Unterordner>` oder `_checked_negative` (geprüft, keine von uns) verschoben, alle Pfade darauf korrigiert, fehlende Zeilen in `funds_status` ergänzt.

## Voraussetzungen

- Python 3 mit openpyxl (im System-`/usr/bin/python3` von macOS vorhanden).
- Die Projektstruktur: `sources/`, `sources/_main_docs/*.xlsx`, `family_tree_github/docs`, `family_tree_github/internal/checks/reviewed_documents.md`.

Die Anweisungen für den Agenten stehen in [SKILL.md](SKILL.md).
