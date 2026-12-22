# Einen Klon für ein anderes Land bauen

> Stand 21.12.2026. Status: **Konzept, nicht getestet.** Beschrieben ist der vorgesehene Weg für Länder-Ableitungen (Beispiel Italien). Kein Klon ist gebaut. Rolle: Länder-Marketing pflegt den Klon, die Skill-Verantwortung betreut das Original (siehe `betrieb-und-pflege.md`, Abschnitte 3 und 4).

## Grundidee

Ein Klon ist eine Kopie der Skill-Ordner, in der nur die landesspezifischen Dateien ausgetauscht sind. Die Regeln und der Ablauf bleiben die des Originals. Ein eigener Schreib-Agent ist dafür nicht nötig und bewusst nicht vorgesehen:

- Ein Agent bringt einen getrennten Kontext. Beim Prüfer (`derivate-pruefer`) ist das der Zweck. Beim Schreiben stört es: Die drei Texte brauchen dasselbe Faktenblatt und sollen zueinander passen.
- Skills sind der übertragbare Teil (offener Agent-Skills-Standard, auch in Copilot). Agenten sind plattformspezifisch.
- Ein Skill-Ordner lässt sich kopieren und anpassen, ohne die Logik zu ändern.

## Was sich ändert und was nicht

| Bleibt wie im Original | Wird im Klon angepasst |
|---|---|
| Grundregeln 1 bis 8 (nur Fakten aus dem Projekttext, nichts ableiten, Fehlendes bleibt fehlend, Aussagen mit Rolle, Namen, Ton, Zuschreibung, Referenzwerte) | Grundregel 9 (Sprache der Ausgabe) |
| Ablauf in Schritten, Format des Faktenblatts, Aufbau des Prüfteils | Persona-Dateien: Steckbrief, Tonalität, Beispiele (gleiche Überschriften wie im Original) |
| genau 7 Checklistenpunkte je Persona, Prüffragen je Kategorie | Wortzahlen je Persona, wenn die Sprache es verlangt |
| Regel „keine erfundenen Fakten“ | `references/lichttechnik-begriffe.md` (Begriffe in der Landessprache) |
| Bezüge der Tonalitätsregeln auf die Grundregeln | `references/tonalitaet.md` (seit 2.1): Wortwahl, Satzbau und Aufbau in der Landessprache |
| Aufbau von `social-posts` und `derivate-pruefung`, Grenzwerte | Referenzwerte und Normen in `references/prueffragen.md` (Land, Freigabe durch die Fachberatung) |
| | Sprache der Ausgabe, Überschriften der Ausgabe, Schlusssätze in `projektbericht-varianten`, `social-posts` und `derivate-pruefung` |

## Schritte

1. **Skill-Ordner kopieren.** `skill/projektbericht-varianten` wird zu `skill/projektbericht-varianten-it`, ebenso `social-posts`, `derivate-pruefung` und `referenz-paket`, wenn die Kette im Land laufen soll. Im Klon `name:` im Frontmatter und die Auslöser in `description` anpassen. Direkt unter dem Titel vermerken: „Klon von `projektbericht-varianten` Version 2.0“.
2. **Persona-Dateien ersetzen.** Eine Länder-Persona ist eine eigene Datei mit denselben Überschriften wie die Kern-Persona. Das Land darf Steckbrief, Tonalität und Beispiele anpassen. Checkliste, Prüffragen und die Regel „keine erfundenen Fakten“ bleiben unverändert.
3. **Sprache umstellen.** Grundregel 9 und alle festen Sätze der Ausgabe (Titel, Trennzeile „Ab hier interner Prüfteil“, Schlusssatz) in die Landessprache bringen. Dasselbe in `social-posts` und `derivate-pruefung`.
4. **Referenzwerte klären.** Die Referenztabelle enthält deutsche Empfehlungen. Das Land ersetzt sie durch eigene oder lässt die Tabelle leer. Jeder Wert bleibt „(Referenzwert ungeprüft)“, bis die Fachberatung des Landes ihn freigibt.
5. **Begriffsliste anpassen.** `lichttechnik-begriffe.md` in der Landessprache, mit den im Land üblichen Fachbegriffen.
6. **Namen und Verweise prüfen.** Die Skills verweisen aufeinander (`referenz-paket` ruft die anderen Skills auf). Im Klon müssen diese Verweise auf die Klon-Namen zeigen, sonst ruft der Klon die deutschen Skills auf.
7. **Grenzwerte gleich halten.** `grenzen.md` in `social-posts` und die Kopie in `derivate-pruefung` müssen im Klon übereinstimmen. Das Bauskript prüft diesen Abgleich bisher nur für das Original.
8. **Bauen.** `werkzeuge/paket_bauen.py` baut bisher ein Plugin mit festen Namen (`SKILL_NAMEN`, `PLUGIN_NUMMERN`, `PLUGIN_NAME`). Für einen Klon braucht es ein eigenes Plugin, zum Beispiel `testimonial-studio-it`, mit eigener Nummerierung. Das Skript ist dafür noch nicht vorbereitet; die Änderung ist klein (Namen aus einer Einstellung lesen), aber nicht gebaut.
9. **Testen.** Die Testeingaben laufen im Klon je in einer frischen Sitzung, ohne dass die Sitzung das Soll sieht (Testmethode: eine frische Sitzung sieht nur den Skill und die Eingabe, nie das Soll). Soll-Dateien und Prüfskripte sind auf Deutsch ausgelegt; vor dem Einsatz prüfen, ob Wort- und Zeichenzählung zur Landessprache passen.
10. **Freigeben.** Das Länder-Marketing gibt den Klon frei. Die Skill-Verantwortung des Originals prüft nur, dass die Regeln unverändert sind.

## Offene Entscheidung: Übersetzung oder direkt in der Landessprache

- **Direkt schreiben:** Der Klon liest den Projekttext und schreibt in der Landessprache. Das ist der Weg dieser Anleitung.
- **Übersetzen:** Ein späterer Übersetzungs-Skill (Ausbaustufe 2, mit Glossar in sechs Sprachen) übersetzt freigegebene deutsche Texte. Das ist nicht gebaut. Eine maschinelle Übersetzung ohne eigene Freigabe deckt das Häkchen aus `betrieb-und-pflege.md`, Abschnitt 5.1, nicht ab.

## Pflege des Klons

Ein Klon ist eine Momentaufnahme. Ändert die Skill-Verantwortung eine Grundregel oder den Ablauf im Original, steht diese Änderung im `CHANGELOG.md`. Das Land prüft dann, ob es sie übernimmt. Der Klon nennt dazu die Version des Originals, von der er stammt.
