# familysearch-film-reader

Sprachen: [English](README.md) / [Русский](README.ru.md) / [Українська](README.uk.md) / [Deutsch](README.de.md)

Teil von [genealogy-skills](../README.de.md).

Sieht ein Buch auf einem FamilySearch-Film (Kirchenbücher, Beichtlisten, Revisionen) in Ihrem eigenen Chrome durch, in dem Sie bei FamilySearch angemeldet sind, ohne etwas herunterzuladen, und nennt die Nummern der Einträge, in denen Ihr Dorf vorkommt: „Geburten 10; Ehen — keine; Todesfälle — keine“. Die Einträge öffnen und laden Sie danach selbst herunter.

## Wie starten

Geben Sie einen Link auf eine Aufnahme und sagen Sie, was gesucht wird, zum Beispiel:

- „Prüfe das Kirchenbuch 1771 von Ladino auf Gorkuchino: https://www.familysearch.org/ark:/61903/3:1:…“

Oder direkt: `/familysearch-film-reader <Link> <Dorf>`.

## Ergebnis

- Eintragsnummern nach Teilen (Geburten, Ehen, Todesfälle) mit der Aufnahme zu jedem; die Paten in diesen Einträgen.
- Einträge anderer Dörfer, in denen Bewohner Ihres Dorfes Paten oder Trauzeugen sind (Spalte «Упоминания»; wenn keine — 0 mit Kommentar).
- Eine Tabelle für die anderen Dörfer desselben Gutsbesitzers: nur Eintragsnummern, als Statistik.
- Zeilen in `sources/_main_docs/metric_books_status.xlsx`: Summen des Buches und eine Zeile je Dorf, Eintragsnummern in Zellkommentaren, reine Statistik grau.
- Fertige Dateinamen für die Einträge, die Sie herunterladen (`1771.02.24_No.10_birth_sel.Gorkukhina…_LadinoVoskresensk`).
- Zweifelhafte Einträge (z. B. ein Bauer desselben Besitzers ohne Dorfnamen).
- Ein Eintrag im Durchsichtsprotokoll `internal/checks/reviewed_documents.md`. Die Website wird nicht geändert.

## Voraussetzungen

- Chrome mit der Erweiterung Claude in Chrome; Anmeldung bei FamilySearch.

Die Anweisungen für den Agenten stehen in [SKILL.md](SKILL.md).
