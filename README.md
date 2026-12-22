# Referenz-Kette: Projektbericht-Varianten und Derivate

Eine Kette von KI-Skills für Beleuchtungs-Referenzprojekte. Aus einem Projekttext entstehen drei Webtexte als Testimonial für den Leuchtenhersteller, je einer für Architektur, Elektroplanung und Lichtplanung, und daraus LinkedIn-Posts je Zielgruppe. Jeder abgeleitete Text wird in frischem Kontext gegen das Faktenblatt geprüft.

Praxisprojekt der Weiterbildung „KI-Manager“, Projektweg A (lauffähiges Werkzeug, hier ein Plugin mit halbautomatischer Skill-Kette).

## Problem

Ein Leuchtenhersteller veröffentlicht Berichte über Referenzprojekte. Jeder Bericht erscheint in einer Fassung für alle Leser. Ein Architekt sucht darin Raumwirkung und Integration, ein Elektroplaner Kennwerte, Montage und Betrieb, eine Lichtplanerin das Lichtkonzept und die Lichttechnik. Zielgruppengerechte Fassungen und Ableitungen für weitere Kanäle von Hand zu schreiben, kostet Zeit, und dabei schleichen sich leicht Zahlen oder Aussagen ein, die nicht belegt sind.

## Die Kette

```
Projekttext
  → referenz-paket (fragt: welche Derivate, welche Personas?)
  → projektbericht-varianten (Faktenblatt, drei Webtexte, interner Prüfteil)
  → social-posts (je Persona ein LinkedIn-Post)
  → derivate-pruefung (frischer Kontext, sieben feste Prüfpunkte)
  → Freigabe durch einen Menschen
```

| Skill | Version | Was er tut |
|---|---|---|
| `projektbericht-varianten` | 2.1 | Faktenblatt; je Persona ein Webtext als Testimonial (Wortwahl, Satzbau und Schluss nach `references/tonalitaet.md`); darunter ein interner Prüfteil mit Einordnung nach Prüffragen, fehlenden Angaben, Prüfprotokoll, Rollen- und Begründungsprüfung |
| `referenz-paket` | 0.1.0 | Startpunkt: erkennt die Eingabe, fragt einmal nach Derivaten und Personas, ruft die Skills auf, sorgt für die Prüfung |
| `social-posts` | 0.1.0 | je Persona ein LinkedIn-Post im festen Format; bei dünner Quelle die Optionen „Mehr Text“ oder „So belassen“ |
| `derivate-pruefung` | 0.1.1 | bewertet Derivate mit sieben Punkten gegen das Faktenblatt; überarbeitet nichts; bewertet nicht ohne Faktenblatt und nicht im selben Gespräch, in dem die Texte entstanden sind |

Geplant, noch nicht gebaut (Status „folgt“ in `skill/referenz-paket/references/optionen.md`): Pressemitteilung für Fach- und Architekturmedien, Newsletter-Teaser, Übersetzung in EN-GB, EN-US, FR, ES, IT, NL.

## Was die Skills nicht tun

- Sie recherchieren nicht und rufen keine Links ab. Sie arbeiten nur mit dem eingefügten Text.
- Sie erfinden, schätzen oder errechnen keine Werte.
- Sie behaupten nie, ein Projekt erfülle eine Norm. Referenzwerte stehen nur im internen Prüfteil und tragen den Zusatz „(Referenzwert ungeprüft)“.
- Sie schreiben das Lichtkonzept nie dem Hersteller zu.
- Sie ersetzen keine menschliche Prüfung. Das eingebaute Prüfprotokoll von `projektbericht-varianten` hat in den Tests seine eigenen Fehler nicht gefunden; der getrennte Skill `derivate-pruefung` in frischem Kontext dagegen alle eingebauten Testfehler. Jeder Text bleibt ein Entwurf.

## Aufbau des Repos

```
skill/                            die Skill-Ordner (offener Agent-Skills-Standard)
  projektbericht-varianten/
  referenz-paket/
  social-posts/
  derivate-pruefung/
plugin/                           Quelle des Claude-Plugins (plugin.json, Prüf-Agent, Anleitung zum Ausprobieren)
werkzeuge/paket_bauen.py          baut Skill-ZIPs und das Plugin nach dist/
tests/                            fünf Testeingaben, Prüfskripte und ihre Tests, Testprotokolle (protokolle/, start/)
beispiele/v2/                     fünf Beispielausgaben (Lauf 6, Version 2.0)
docs/klon-bauen.md                Anleitung für Länder-Klone (Konzept)
docs/projektbeschreibung-lang.md  Projektbeschreibung, ausführliche Fassung
CHANGELOG.md                      Versionen
```

## Installation

Fertige Pakete stehen unter „Releases“: `testimonial-studio-plugin.zip` (alle vier Skills und der Prüf-Agent) und je Skill eine ZIP.

Selbst bauen (aus dem Repo-Wurzelordner): `python3 werkzeuge/paket_bauen.py`. In `dist/` entstehen je Skill eine ZIP und `testimonial-studio-plugin.zip`. In die Pakete gelangen nur `SKILL.md` und die Ordner `references/`, `scripts/`, `assets/`.

**Claude, Plugin:** `testimonial-studio-plugin.zip` installieren. Im Plugin tragen die Skills eine Nummer, die die Reihenfolge zeigt: `1-referenz-paket`, `2-projektbericht-varianten`, `3-social-posts`, `4-derivate-pruefung`. Gestartet wird nur Schritt 1: `/testimonial-studio:1-referenz-paket`. Das Plugin ist in Claude installiert und getestet, auch der Weg über den Prüf-Agenten `derivate-pruefer`. Ein älteres Plugin `referenz-kette` vorher deinstallieren.

**Claude, einzelne Skills:** die ZIPs je Skill als Skills hochladen. Start mit einem Projekttext und „Referenz-Paket bitte“ oder direkt mit „Erstelle Projektbericht-Varianten aus diesem Text: …“.

**Microsoft 365 Copilot:** Die Skills folgen dem offenen Standard, den auch Copilot verwendet. Ein Test in Copilot steht aus. Ohne Unteraufträge gibt `referenz-paket` für die Prüfung einen Übergabeblock für einen neuen Chat aus.

## Ausprobieren

Am einfachsten mit dem Plugin: `testimonial-studio-plugin.zip` enthält den Ordner `beispieleingaben/` mit den fünf Beispieltexten und der Anleitung `SO-TESTEST-DU.md` (Quelle: `plugin/so-testest-du.md`) mit fünf Startfällen. Ohne Plugin: den Text einer Datei aus `tests/eingaben/` einfügen.

## Testen

Jede Testeingabe läuft in einer frischen Sitzung, die kein Soll sieht. `tests/pruefskript.py` prüft Wortzahlen und Zahlen ohne Fundstelle der Webtexte, `tests/derivate_pruefskript.py` Zeichen, Hashtags und Zahlen der Posts. Die Skripte und das Bauskript sind mit pytest getestet: `python3 -m pytest tests`. Die Nachweise der Entwicklung liegen im Repo: fünf vollständige Beispielausgaben der Version 2.0 in `beispiele/v2/` (Webtexte, Faktenblatt und Prüfteile je Eingabe) und die Testprotokolle in `tests/protokolle/` und `tests/start/`. Die Soll-Dateien der Entwicklung liegen nicht in diesem Repo.

## Anonymisierung

Keine Personennamen, keine Namen von Planungsbüros oder Bauherrschaft. Der Leuchtenhersteller und seine Produkte stehen im Repo als `[Hersteller]` und `[Produktname]`; im echten Einsatz übernimmt der Skill die Namen aus dem Projekttext. Gebäude und Orte der Testeingaben werden beim Namen genannt. Ein Gebäudename (Testeingabe 03) enthält einen Firmennamen; er bleibt nach bewusster Entscheidung stehen. Die Persona-Namen sind fiktiv. Die Testeingaben sind eigene, neu geschriebene Texte auf Grundlage realer Projektseiten; Originaltexte liegen nicht im Repo.
