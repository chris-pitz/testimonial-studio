# Regression der Kette mit Webtexten aus Version 2.1 (21.12.2026)

Ziel: `social-posts` 0.1.0 und `derivate-pruefung` 0.1.1 mit den neuen Webtexten (Lauf 9 für 01, 02, 05; Lauf 10 für 03, 04) testen. Methode wie sonst: je Eingabe eine frische Sitzung, nur Skill-Ordner und Eingabe; Prüfung in neuen Sitzungen mit Faktenblatt und Posts, ohne Kenntnis der Entstehung. Keine Skill-Änderung in diesem Lauf.

## Ergebnis

| Eingabe | Architekt | Elektroplaner | Lichtplanerin |
|---|---|---|---|
| 01 Contemplation | freigabefähig | **überarbeiten** (Punkt 4) | freigabefähig |
| 02 Museum | freigabefähig | freigabefähig | freigabefähig |
| 03 Work | freigabefähig | freigabefähig | freigabefähig |
| 04 Öffentlich | freigabefähig | freigabefähig | freigabefähig |
| 05 Dünn | überarbeiten (Punkte 3, 6) | überarbeiten (Punkt 6) | überarbeiten (Punkte 3, 6) |

## Befunde

- **01 Elektroplaner, Punkt 4:** Der Post stellt die Begründung „Neue Steuerleitungen ließen sich nicht nachträglich verlegen, deshalb arbeitet die Steuerung drahtlos“ als Tatsache dar. Das Faktenblatt kennzeichnet sie als „laut Projekttext“ (Feld G). Das ist ein Verstoß gegen Grundregel 4 von `social-posts`, den der Prüfer in frischem Kontext gefunden hat. Die Kette hat wie vorgesehen funktioniert (Schreiben, getrennte Prüfung, Mensch gibt frei). Der Post muss vor Veröffentlichung überarbeitet werden (Rolle ergänzen oder die Begründung weglassen).
- **05, Punkt 6:** Erwartet. Die Posts bleiben unter 600 Zeichen (416, 405, 420), der Block „Dünne Quelle“ mit beiden Gründen und beiden Optionen steht nach den Posts. Das entspricht dem erwarteten Verhalten bei dünner Quelle.
- **05, Punkt 3:** Der Prüfer wertet „Laut Projektbericht ist es die schönste Stadthalle der Region“ als nicht erfüllt, weil die Aussage nur in Feld K steht. Der Post nennt sie mit Rolle, nicht als Tatsache. Punkt 3 von `pruefpunkte.md` unterscheidet nicht, ob eine Rolle genannt ist. Kleine Unschärfe, siehe Nachbesserung.
- Sonst keine Befunde. Die neuen Webtexte (Tonalität, Fragen im Schluss, Länge der Lichtplanerin) stören `social-posts` und `derivate-pruefung` nicht.

## Nachbesserung (Entscheidung der Skill-Verantwortung am 21.12.2026)

- `derivate-pruefung/references/pruefpunkte.md`, Punkt 3: Eine Spitzenaussage aus Feld K, die der Text ausdrücklich als Aussage einer Rolle oder der Quelle nennt, ist keine Tatsachenbehauptung; sie bewertet Punkt 4.
- `social-posts/SKILL.md`, Grundregel 4: Begründungen („deshalb“, „weil“), die das Faktenblatt als „laut Projekttext“ kennzeichnet, stehen nur mit Rolle oder gar nicht, auch im Hook.
- Plugin neu gebaut, Tests grün. Kein erneuter Testlauf; die Änderungen sind Klarstellungen.
