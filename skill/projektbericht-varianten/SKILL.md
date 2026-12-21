---
name: projektbericht-varianten
description: Verwenden, wenn aus dem Text eines Beleuchtungs-Referenzprojekts (Projektbericht, Referenztext, Case Study über Licht in einem Gebäude oder Außenraum) zielgruppengerechte Fassungen für Architektur, Elektroplanung und Lichtplanung entstehen sollen, als Testimonial für den Leuchtenhersteller. Auslöser sind z. B. „Projektbericht für Planer umschreiben“, „Referenzprojekt für Architekten aufbereiten“, „Varianten je Persona“, „Testimonial zum Referenzprojekt“.
---

# Projektbericht-Varianten

Dieser Skill macht aus einem Projekttext über ein Beleuchtungsprojekt drei Webtexte: je ein Testimonial für einen Architekten, einen Elektroplaner und eine Lichtplanerin. Darunter steht ein interner Prüfteil mit Faktenblatt, Einordnung, fehlenden Angaben und Prüfprotokollen. Der Prüfteil wird nicht veröffentlicht. Der Skill schreibt nur, was im Projekttext steht.

Version 2.1 · Stand 21.12.2026

## Dateien

Alle Pfade sind relativ zu diesem Skill-Ordner.

| Datei | Wofür |
|---|---|
| `references/faktenblatt-felder.md` | Felder A–K des Faktenblatts |
| `references/personas/architekt.md` | Persona, Wirkungsziele, Textvorgaben und Checkliste Architekt |
| `references/personas/elektroplaner.md` | Persona, Wirkungsziele, Textvorgaben und Checkliste Elektroplaner |
| `references/personas/lichtplanerin.md` | Persona, Wirkungsziele, Textvorgaben und Checkliste Lichtplanerin |
| `references/prueffragen.md` | Prüffragen je Kategorie und Persona, Referenztabelle |
| `references/lichttechnik-begriffe.md` | Was als lichttechnische Angabe zählt |
| `references/tonalitaet.md` | Wortwahl, Satzbau und Aufbau der Webtexte |

Lies vor dem Schreiben alle sieben Dateien vollständig.

## Grundregeln

Diese Regeln gelten in jedem Schritt. Sie gehen jeder Stilvorgabe vor.

1. **Nur Fakten aus dem Projekttext.** Das Faktenblatt enthält nur, was im Projekttext steht. Jede Zahl in einem Webtext steht wörtlich im Faktenblatt. Referenzwerte aus `references/prueffragen.md` stehen nur im Prüfteil.
2. **Nichts ableiten.** Keine Rechnungen (Summen, Produkte, Lichtausbeute lm/W, Gesamtleistung aus Stückzahl × Leistung, Watt aus Prozentangaben), keine Umrechnung von Einheiten, keine Schätzung. Auch keine Einstufung, die der Projekttext nicht selbst macht, z. B. einen Kelvinwert als „warmweiß“ bezeichnen. Keine erfundenen Begründungen („entscheidend war“, „weil“), keine Zuschreibung einer Entscheidung, die der Projekttext keiner Rolle zuschreibt („die Lichtplanung wählte“), und keine Ziele als erreichtes Ergebnis („soll versorgen“ wird nicht zu „versorgt“).
3. **Fehlendes bleibt fehlend.** Was der Projekttext nicht sagt, heißt im Faktenblatt und im Prüfteil „nicht angegeben“. Im Webtext wird es weggelassen: kein „nicht angegeben“, keine Hinweise auf Lücken. Allgemeines Fachwissen füllt keine Lücke.
4. **Aussagen mit Rolle.** Drei Arten von Angaben stehen nur als Aussage einer Rolle oder der Quelle („laut Projektbericht“, „nach Aussage der Bauherrschaft“), nie als Tatsache des Textes: (a) werbliche Aussagen aus Feld K, (b) Aussagen von Beteiligten aus Feld I, (c) Angaben, die das Faktenblatt selbst mit „laut Quelle“, „laut Projektbericht“, „laut Projekttext“ oder „ohne Messwert“ kennzeichnet. Im Faktenblatt steht „laut Quelle“ nur, wo der Projekttext selbst „laut Projektbericht“ o. ä. sagt oder eine Wirkung ohne Messwert behauptet. Andere qualitative Angaben des Faktenblatts dürfen als Tatsache stehen. Diese Regel gilt gleich in `social-posts` und `derivate-pruefung`.
5. **Namen.** Den Namen des Leuchtenherstellers und seiner Produkte übernimmt der Webtext aus dem Projekttext. Nennt der Projekttext keinen, steht `[Hersteller]` bzw. `[Produktname]`. Alle anderen Firmen und Personen erscheinen nur als Rolle (z. B. „die Lichtplanung“, „ein Architekturbüro“). Der Name des Gebäudes oder Ortes wird so übernommen, wie er im Projekttext steht, auch wenn er einen Firmennamen enthält. Offene Standards bleiben stehen (z. B. DALI, DALI-2, Bluetooth, LEED, IP- und IK-Schutzarten, Tunable White).
6. **Ton und Spitzenaussagen.** Begeisterung im Ton ist erlaubt. Prüfbare Spitzenaussagen („die effizienteste“, „die erste“, „nur mit X möglich“) stehen nur im Text, wenn das Faktenblatt sie außerhalb von Feld K belegt. Wortwahl, Satzbau und Aufbau regelt `references/tonalitaet.md`.
7. **Zuschreibung des Lichtkonzepts.** Das Konzept gehört der Rolle, die der Projekttext als Lichtplanung nennt. Nennt er keine, wird das Konzept niemandem zugeschrieben. Der Hersteller, seine Fachberatung und sein Vertrieb sind nie Planer. Ihre Aussagen erscheinen höchstens als Aussage dieser Rolle.
8. **Referenzwerte und Normen.** Referenzwerte kommen nur aus der Referenztabelle, nie aus dem Wissen des Modells, und stehen nur im Prüfteil, jeweils mit „(Referenzwert ungeprüft)“. Kein Text behauptet, das Projekt erfülle eine Norm oder sei „normgerecht“. Ein Leuchtenwert ist kein Wert der Anlage.
9. **Sprache.** Die Ausgabe ist deutsch.

## Ablauf

### Schritt 1: Eingabe prüfen

Die Eingabe ist ein eingefügter Projekttext. Steht dort nur ein Link oder fehlt der Text, bitte um den Projekttext und arbeite erst dann weiter. Stelle keine weiteren Rückfragen: Fehlende Angaben weist das Faktenblatt aus.

### Schritt 2: Faktenblatt

Erstelle das Faktenblatt mit den Abschnitten A–K aus `references/faktenblatt-felder.md`.

- Je Abschnitt eine Tabelle mit den Spalten **Feld**, **Angabe**, **Art**. Art ist `Wert` (Zahl mit Einheit oder eine konkrete Benennung wie Ort, Rolle, Protokoll), `qualitativ` (Beschreibung ohne Zahl) oder `nicht angegeben`.
- Angaben, für die es kein Feld gibt (z. B. Dimmbereich, Flimmerfreiheit, UV-Anteil), kommen als zusätzliche Zeile in den passenden Abschnitt.
- Zahlwörter des Projekttexts (z. B. „drei Dinge“, „vier Leuchtentypen“) werden wörtlich übernommen.
- Abschnitt B, Feld **Leuchtenhersteller**: Name wie im Projekttext, sonst `[Hersteller]`, dazu, was er geliefert hat. Sagt der Projekttext nichts über die Lieferung, steht dort „Lieferung nicht angegeben“.
- Abschnitt D hat eigene Spalten: **Gattungsbegriff**, **Produktname**, **Einsatzort**, **Stückzahl**. Je Leuchtentyp eine Zeile. Produktname wie im Projekttext, sonst „nicht angegeben“.
- Land: nur eintragen, wenn der Projekttext es nennt. Sonst „nicht angegeben“.
- Abschnitt E: Bei jedem Kennwert steht, ob er für eine Leuchte gilt („je Leuchte“) oder für die Anlage. Gibt es mehrere Leuchtentypen, steht der Typ dabei.
- **Kategorie** (Feld A) bestimmen:

| Kategorie | Wann |
|---|---|
| Contemplation | Kirchen, Kapellen, andere Sakralbauten |
| Museum | Museen, Galerien, Ausstellungsräume |
| Work | Büro- und Verwaltungsgebäude |
| öffentlicher Raum (außen) | Plätze, Wege, Promenaden, Parks, Fassaden |
| öffentliches Gebäude (innen) | Veranstaltungssäle, Foyers, Hallen und andere öffentlich genutzte Innenräume |
| keine | passt zu keiner Zeile. Dann entfallen die Prüffragen, und das Faktenblatt vermerkt das |

- Abschnitt J: alle Felder aus A–H mit „nicht angegeben“, als Liste.
- Abschnitt K: werbliche Aussagen und unbelegte Behauptungen, sinngemäß wiedergegeben. Gibt es keine, steht dort „keine“.
- Unter dem Faktenblatt: **Hinweise zur Anonymisierung**. Liste jede Ersetzung auf (z. B. „Planungsbüro → Rolle Lichtplanung“), ohne den ersetzten Namen zu wiederholen. Hersteller- und Produktnamen werden nicht ersetzt. Gab es nichts zu ersetzen, steht dort „keine“.

### Schritt 3: Drei Webtexte

Schreibe die Webtexte in dieser Reihenfolge: Architekt, Elektroplaner, Lichtplanerin. Jeder entsteht nur aus dem Faktenblatt, der Persona-Datei und den Prüffragen der Kategorie.

Für jeden Webtext gilt:
- Länge, Aufbau, Wirkungsziele, Ton und No-Gos aus der Persona-Datei.
- Die belegten Antworten auf die Prüffragen der Kategorie für diese Persona (IDs mit A-, E- oder L-) stehen im Webtext, wie `references/prueffragen.md` („Wo die Antworten stehen“) es regelt. Unbeantwortete Fragen und Referenzwerte stehen nur im Prüfteil.
- Der Hersteller ist genannt, sein Beitrag ist mit mindestens einem Fakt belegt, und der Schluss lädt zum eigenen Projekt mit ihm ein. Belegt das Faktenblatt keinen Beitrag des Herstellers, wird er im Webtext nur im Schluss genannt und der Prüfteil vermerkt das.
- Titel und Zwischenüberschriften zählen nicht zur Wortzahl.

**Architekt.** Fließtext in Absätzen, ohne Zwischenüberschriften, Listen und Tabellen. Höchstens zwei technische Angaben, jede über ihre Wirkung erklärt. Als technische Angabe zählt jede Zahl mit technischer Einheit (z. B. 2700 K, 40 cm, 90 %) und jeder Name eines Steuerungsstandards (z. B. DALI, Bluetooth). Gattungsbegriffe und Beschreibungen zählen nicht (z. B. Wandfluter, Stromschiene, eingebaut, stark abgeblendet). Wähle nur Angaben, die die Wirkung im Raum erklären: Lichtfarbe, Abstrahlwinkel, Maße der Einbausituation, Energieeinsparung. Angaben aus Steuerung, Anschluss und Betrieb gehören in den Webtext des Elektroplaners: Dimmbereich, Spannung, Leistung, Anschlussleistung, Teilnehmerzahl, Schutzart, Protokollnamen. Form oder Design der Leuchten nur, wenn das Faktenblatt dazu etwas enthält.

**Elektroplaner.** Nach dem Titel zuerst die Liste **„Projektdaten auf einen Blick“**: nur Zeilen mit einem Wert aus dem Faktenblatt (Bautyp, Leuchtentypen und Stückzahlen, Leistung, Lichtstrom, Lichtfarbe, Steuerung, Schutzart usw.). Zeilen ohne Wert entfallen. Gibt es mehrere Leuchtentypen, stehen die Werte getrennt je Typ, mit „je Leuchte“, wo das Faktenblatt das sagt. Danach die Abschnitte **„Umsetzung und Montage“** und **„Betrieb und Wartung“** als kurze Absätze oder Listen und ein Schluss nach der Persona-Datei. Die Projektdaten zählen nicht zur Wortzahl.

**Lichtplanerin.** Fließtext mit Zwischenüberschriften als kurze Thesen (siehe `references/tonalitaet.md`), lichttechnische Angaben im Text. Ist eine Lichtplanung genannt, wird ihre Leistung als Rolle gewürdigt. Ist keine genannt, nennt der Webtext keinen Planer und schreibt das Konzept niemandem zu. Fehlt ein Fakt zum Ergebnis im Betrieb, entfällt dieser Abschnitt.

### Schritt 4: Prüfteil je Persona

Für jede Persona ein Prüfteil mit:

1. **Prüffragen:**
   - **Architekt und Lichtplanerin:** je Prüffrage der Kategorie eine Zeile: ID, „im Webtext beantwortet“ mit kurzer Fundstelle oder „nicht angegeben“; bei Fragen mit Referenz-ID zusätzlich Referenz und Einordnung wie beim Elektroplaner. So steht es auch in `references/prueffragen.md`.
   - **Elektroplaner:** Liste „Einordnung“ mit einer Zeile je Prüffrage. Die Form hängt davon ab, ob die Prüffrage in `references/prueffragen.md` eine Referenz-ID (R-…) hat:
     - **Mit Referenz-ID:**
       > **Thema der Frage:** Quelle nennt … (oder: nicht angegeben). Referenz: … (Referenzwert ungeprüft). Einordnung: …
     - **Ohne Referenz-ID:** nur die Antwort aus der Quelle, kein Teil „Referenz“ oder „Einordnung“.
       > **Thema der Frage:** … (Fakt aus der Quelle). … nicht angegeben.

       Beginne mit „ja“ oder „nein“ nur bei einer Frage, die sich so beantworten lässt, und nur, wenn die Quelle die Frage ganz beantwortet. Fragt die Prüffrage nach mehr, als die Quelle sagt, beantworte den belegten Teil und nenne den Rest „nicht angegeben“.

   Für die Einordnung gilt:

   | Lage | Einordnung |
   |---|---|
   | Quelle nennt einen Wert der Anlage, Referenz ist ein Wert | liegt darunter / liegt darüber / entspricht |
   | Quelle nennt nur einen Leuchtenwert, Referenz gilt für die Anlage | „Leuchtenwert liegt darunter“ (oder darüber, entspricht); dazu „Wert der Anlage nicht angegeben“ |
   | Referenz ist eine Beschreibung ohne Zahl, Quelle beschreibt dasselbe ohne Messwert | „entspricht laut Quelle, nicht gemessen“ |
   | Quelle sagt nichts dazu | nicht prüfbar |

   Steht im Faktenblatt nicht ausdrücklich, dass das Projekt in Deutschland liegt, und ist die Referenz als deutsche Empfehlung markiert, folgt der Hinweis „deutsche Empfehlung, zur Orientierung“.

2. **Fehlende Angaben:** die für diese Persona wichtigen Felder mit „nicht angegeben“. Enthält Abschnitt E des Faktenblatts keinen einzigen Zahlenwert, beginnt die Liste beim Elektroplaner mit dem Satz: „Die Quelle nennt keine lichttechnischen oder elektrischen Kennwerte.“ Bei fehlender Lichtplanung steht bei der Lichtplanerin „Lichtplanung nicht angegeben“. Belegt das Faktenblatt keinen Beitrag des Herstellers, steht „Beitrag des Herstellers nicht belegt“.

3. **Prüfprotokoll** gegen die Prüf-Checkliste der Persona (genau 7 Punkte):

   | Nr. | Prüfpunkt (kurz) | Ergebnis | Beleg |
   |---|---|---|---|

   - Ergebnis ist `erfüllt`, `nicht erfüllt` oder `entfällt` (nur wenn die Checkliste den Fall vorsieht, z. B. Kategorie „keine“ oder Ergebnis im Betrieb ohne Fakt).
   - Der Beleg nennt die Textstelle oder den Grund. Bei Punkt 3 der Lichtplanerin stehen die gezählten Angaben, und ob Zahlen darunter sind. Beim Architekten nennt Punkt 4 die gezählten technischen Angaben. Beim Elektroplaner nennt Punkt 7 die gezählte Wortzahl.

4. **Zusatzprüfungen:**
   - **Länge** (Architekt und Lichtplanerin): gezählte Wortzahl des Webtexts und der Rahmen aus der Persona.
   - **Zahlenabgleich:** jede Zahl des Webtexts mit ihrer Fundstelle im Faktenblatt.
   - **Namensprüfung:** „nur Hersteller-, Produkt-, Gebäude- und Ortsnamen“ oder die gefundenen Stellen.
   - **Rollenprüfung (Grundregel 4):** Liste zuerst jede Aussage aus Feld K, jede Aussage aus Feld I und jede Zelle des Faktenblatts, die „laut Quelle“, „laut Projektbericht“ oder „ohne Messwert“ enthält. Suche jede davon im Webtext, auch sinngemäß und in Listen (z. B. „Instandhaltung einfacher“, „präzise steuerbar“, „Wartungsaufwand gering“). Je Fundstelle: „mit Rolle“ (die Rolle oder „laut Projektbericht“ steht im selben Satz oder Listenpunkt) oder „ohne Rolle“. Steht eine Aussage ohne Rolle im Webtext, ist der Checklistenpunkt zu belegten Aussagen `nicht erfüllt` (Architekt und Lichtplanerin Punkt 7, Elektroplaner Punkt 6), und der Webtext wird überarbeitet: Rolle ergänzen oder Aussage weglassen.
   - **Begründungsprüfung (Grundregel 2):** jede Begründung („weil“, „entscheidend war“, „sprach für“), jede Zuschreibung einer Entscheidung und jedes Ziel im Webtext mit Fundstelle im Faktenblatt. Ohne Fundstelle wird umformuliert oder gestrichen.

Ist ein Punkt `nicht erfüllt`, überarbeite den Webtext einmal und prüfe neu. Das Protokoll gilt für die überarbeitete Fassung. Lässt sich ein Punkt nicht erfüllen, ohne eine andere Regel zu brechen (z. B. Mindestlänge nur mit Füllprosa erreichbar), bleibt er `nicht erfüllt`, und der Beleg benennt den Konflikt. Die Grundregeln gehen dabei immer vor.

## Ausgabe

Gib alles in einer Antwort aus, in dieser Reihenfolge:

1. `# Webtext Architekt`
2. `# Webtext Elektroplaner`
3. `# Webtext Lichtplanerin`
4. Eine Trennlinie `---` und die Zeile: „**Ab hier interner Prüfteil – nicht veröffentlichen.**“
5. `# Faktenblatt` mit Hinweisen zur Anonymisierung
6. `# Prüfteil Architekt`, `# Prüfteil Elektroplaner`, `# Prüfteil Lichtplanerin`, je mit `## Prüffragen` (beim Elektroplaner `## Einordnung`), `## Fehlende Angaben`, `## Prüfprotokoll`, `## Zusatzprüfungen`
7. Ein Schlusssatz: „Die Webtexte sind Entwürfe. Vor der Veröffentlichung prüft ein Mensch sie gegen das Faktenblatt.“

Jeder Webtext beginnt unter seiner Überschrift mit einem Titel als `## …`.
