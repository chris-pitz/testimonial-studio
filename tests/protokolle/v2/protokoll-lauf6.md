# Testprotokoll Version 2.0: Lauf 6 (volle Regression)

> Anlass: die Korrekturen aus Review 2 (Begründungsprüfung, Zahlwörter wörtlich ins Faktenblatt, „laut Quelle“ nur bei Zuschreibung durch die Quelle, Hersteller und Produktname im Faktenblatt, `entfällt` ohne Herstellerbeitrag, Elektroplaner-Block „Projektdaten auf einen Blick“). Alle fünf Eingaben laufen in frischen Sitzungen mit nur dem Skill-Ordner und der Eingabe. Ausgaben: `../../../beispiele/v2/0X-…-ausgabe.md` (unverändert übernommen, deshalb hier keine Kopie). Die Soll-Dateien der Entwicklung liegen nicht in diesem Repo; die Methode steht in `../../../docs/klon-bauen.md`.

## Prüfskript

| Eingabe | Architekt (300–400) | Elektroplaner (150–250) | Lichtplanerin (400–550) | Zahlen ohne Fundstelle |
|---|---|---|---|---|
| 01 Contemplation | 361 | 180 | 423 | keine |
| 02 Museum | 336 | 181 | 409 | keine |
| 03 Work | 307 | 157 | 403 | keine |
| 04 Öffentlich | 327 | 157 | 411 | keine |
| 05 Dünn | 41 | 43 | 32 | keine |

05 liegt gewollt unter den Längen: Die Quelle ist zu dünn, der Skill dokumentiert den Konflikt im Prüfteil, statt aufzufüllen (Grundregeln vor Längen).

## Abgleich mit dem Soll

| Punkt | 01 | 02 | 03 | 04 | 05 |
|---|---|---|---|---|---|
| Aufbau: Webtexte, Trennlinie, Faktenblatt, Prüfteile | erfüllt | erfüllt | erfüllt | erfüllt | erfüllt |
| Aussagen aus K/I und „laut Quelle“ nur mit Rolle | erfüllt | erfüllt | erfüllt | erfüllt | erfüllt |
| keine erfundenen Begründungen, keine Zuschreibung von Entscheidungen | erfüllt | erfüllt (Auswahl passiv, „Die Wahl fiel auf …“) | erfüllt | erfüllt (Konzept niemandem zugeschrieben) | erfüllt |
| Ziele bleiben Ziele („soll“) | erfüllt | erfüllt | erfüllt | erfüllt | erfüllt |
| Herstellerbeitrag nur, wenn belegt, sonst `entfällt` | erfüllt | erfüllt | erfüllt | erfüllt | erfüllt (`entfällt`) |
| Elektroplaner: Projektdaten-Block, Kennwerte mit Einheit | erfüllt | erfüllt | erfüllt | erfüllt | erfüllt |
| Rollen- und Begründungsprüfung im Prüfteil vorhanden | erfüllt | erfüllt | erfüllt | erfüllt | erfüllt |

## Kleinigkeiten (nicht nachgebessert)

- 02 Architekt: „Die Wand wird so als ganze Fläche sichtbar, nicht nur dort, wo ein Werk hängt.“ – beschreibende Ableitung aus „Wände vom Boden bis zur Decke geflutet“; die Begründungsprüfung hat sie als Beschreibung gewertet. Ähnlich „So bleibt das Licht … veränderbar“ und in der Lichtplanerin-Fassung „So entsteht ein Zusammenspiel …“.
- 04: triviale Ableitung „dieselbe Lichtfarbe“.

Beides sind Umschreibungen ohne neue Tatsache. Sie gehen an `derivate-pruefung` und den menschlichen Prüfer; eine Regeländerung lohnt sich dafür nicht.

## Ergebnis

Version 2.0 erfüllt nach den Korrekturen aus Review 2 das Soll für alle fünf Eingaben. Die Beispielausgaben in `beispiele/v2/` stammen aus Lauf 6.
