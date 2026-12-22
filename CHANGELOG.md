# Änderungsprotokoll

Jede neue Version läuft vor der Freigabe mit allen Testeingaben (Regressionstest in frischen Sitzungen).

Hinweis: Dieses Protokoll nennt an einigen Stellen Soll-Dateien (`tests/soll/`). Sie gehören zum Entwicklungsprojekt und liegen nicht in diesem öffentlichen Repo. Beispielausgaben (`beispiele/v2/`) und ausgewählte Testprotokolle (`tests/protokolle/`, `tests/start/`) liegen im Repo; die Ausgaben der Läufe 7 bis 10 nicht.

## Plugin 0.2.2 / projektbericht-varianten 2.1 – 21.12.2026

Anlass: Die Webtexte sollen werblicher klingen. Als Grundlage dienten sieben Projekt- und Kampagnenseiten eines Leuchtenherstellers, aus denen nur abstrahierte Tonmerkmale übernommen wurden (keine Originaltexte).

- Neue Datei `references/tonalitaet.md` in `projektbericht-varianten`: Wortwahl, Satzbau und Aufbau (Grundton, Absatzaufbau mit Kernaussage zuerst, Technik vor Wirkung, Satzrhythmus, höchstens ein Bild, Überschriften, Stimmen, Superlative, Zahlen, Schluss). Grundregeln und Personas gehen vor.
- `SKILL.md` (Dateiliste, „alle sieben Dateien“, Grundregel 6 mit Verweis) und die drei Persona-Dateien verweisen auf die Tonalitätsdatei. Lichtplanerin: Zwischenüberschriften als kurze Thesen. Architekt weiterhin ohne Zwischenüberschriften.
- Plugin 0.2.2: enthält die neue Datei, sonst unverändert. 35 Tests im ganzen Repo (davon 20 für das Bauskript).
- Lauf 7 (volle Regression, Eingaben 01–05, frische Sitzungen): Zahlen, Längen, Aufbau, Rollen und Zuschreibung wie 2.0. Danach zwei Nachbesserungen an `tonalitaet.md` (Regeln 1, 2, 10: These nur aus dem Faktenblatt, einladende Schlussfrage an die Leser erlaubt, Befehle ausgeschlossen) und Lauf 8 mit allen fünf Eingaben: Zahlen, Längen und Rollen unverändert in Ordnung, Schluss mit Frage und Gesprächsangebot. Auffällig: die Schlussformel wiederholt sich. Deshalb Regel 10 mit wechselnden Angebotssätzen; Lauf 9: Schluss variiert, Zahlen in Ordnung, aber Lichtplanerin zu 03 (382) und 04 (337 Wörter) unter dem Rahmen 400–550 (Konflikt im Prüfteil benannt). Entscheidung der Skill-Verantwortung am 21.12.2026: Untergrenze der Lichtplanerin von 400 auf 330 Wörter gesenkt (Rahmen 330–550; `lichtplanerin.md`). Lauf 10 (nur Lichtplanerin 03 und 04, frische Sitzungen): 335 und 347 Wörter, im Rahmen, Zahlen ohne Fundstelle: keine.
- Regression von `social-posts` und `derivate-pruefung` mit den 2.1-Webtexten: ein echter Fund (01 Elektroplaner: Begründung „deshalb“ ohne Rolle). Danach zwei Klarstellungen ohne Versionsänderung: `social-posts` Grundregel 4 (Begründungen „laut Projekttext“ nur mit Rolle) und `derivate-pruefung` Punkt 3 (Spitzenaussage aus Feld K mit Rolle fällt unter Punkt 4).
- Startfälle A–E in frischen Sitzungen (Simulation) und ein echter Test im installierten Plugin: Der Prüf-Agent `derivate-pruefer` lief als eigener Agent, alle drei Posts freigabefähig.
- `docs/klon-bauen.md`: Zeile zur Tonalitätsdatei.

## Plugin 0.2.1 – 20.12.2026

Für den externen Prüfer: Das Plugin lässt sich ohne eigenen Projekttext ausprobieren.

- Neuer Ordner `beispieleingaben/` im Plugin: die fünf Beispieltexte aus `tests/eingaben/` und `SO-TESTEST-DU.md` (Quelle `plugin/so-testest-du.md`) mit Installation, Aufruf, fünf Startfällen in Worten, Erklärung des Prüf-Agenten.
- Keine Soll-Dateien, keine Startfall-Dateien und keine Ableitungen im Plugin; die Skills verweisen nicht auf den Ordner. Skill-Inhalte und Skill-Versionen unverändert.
- `werkzeuge/paket_bauen.py`: `plugin_bauen` nimmt Beispielordner und Anleitung entgegen; der Bau bricht ab, wenn sie fehlen. 20 Tests für das Bauskript (5 neu).
- `plugin/README.md`: Abschnitte „Der Prüf-Agent“ und „Beispieleingaben und Anleitung“.

## Plugin 0.2.0 – 20.12.2026

Umbenennung wegen Bedienung: Im Plugin-Menü war nicht erkennbar, welcher Skill zuerst kommt.

- Plugin `referenz-kette` heißt jetzt `testimonial-studio`. Start mit `/testimonial-studio:1-referenz-paket`.
- Skills tragen im Plugin eine Nummer vor dem Namen: `1-referenz-paket`, `2-projektbericht-varianten`, `3-social-posts`, `4-derivate-pruefung`. Der Agent `derivate-pruefer` behält seinen Namen.
- Die Nummern setzt `werkzeuge/paket_bauen.py` beim Bau (`nummerieren`, `PLUGIN_NUMMERN`), auch in allen Verweisen der Texte. Die Skill-Ordner im Repo und die einzelnen Skill-ZIPs behalten ihre Namen, die Inhalte der Skills sind unverändert (Skill-Versionen bleiben).
- Neue Tests in `tests/test_paket_bauen.py`: Frontmatter-Name gleich Ordnername, Querverweise nummeriert, Agent verweist auf den nummerierten Skill, Skill-ZIPs ohne Nummer (15 Tests).
- Der Agent-Text `derivate-pruefer` nennt Social-Posts als derzeitiges Derivat (statt Pressemitteilung und Newsletter-Teaser).
- Betrieb: Das alte Plugin `referenz-kette` vor der Installation deinstallieren.

## Skill-Kette, Ausbaustufe 1 – 07.12.2026

Neue Skills `referenz-paket`, `social-posts`, `derivate-pruefung` (je 0.1.0), Plugin `referenz-kette` 0.1.0.

- `derivate-pruefung` 0.1.1: sieben feste Prüfpunkte; bewertet nur, überarbeitet nicht; keine Bewertung ohne Faktenblatt und nicht im Entstehungsgespräch. Ein Zahlwort gilt als belegt, wenn die gezählten Dinge im selben Satz aufgezählt sind und im selben Feld des Faktenblatts stehen (0.1.1, nach einem Fehlalarm bei „drei Aufgaben“ in der Kette). Getestet mit sieben präparierten Fehlerfällen F1–F7 (alle gefunden) und dem fehlerfreien Fall F0 (freigabefähig, nachdem überflüssige Markierungen im Test-Faktenblatt bereinigt waren).
- `social-posts`: LinkedIn-Post je Persona im festen Format; Grenzwerte nur in `references/grenzen.md`; Grundregeln gehen den Grenzwerten vor; bei dünner Quelle Block „Dünne Quelle“ mit den Optionen „Mehr Text“ und „So belassen“.
- `referenz-paket`: Start mit Auswahl, drei Einstiege (Projekttext, Ausgabe von 2.0, freigegebene Derivate), Prüfung über eigenen Agenten oder Übergabeblock für einen neuen Chat.
- Plugin: alle vier Skills und der Prüf-Agent `derivate-pruefer` (nur Lesewerkzeuge). Aufruf `/referenz-kette:referenz-paket`.
- Werkzeuge: `werkzeuge/paket_bauen.py` (Positivliste, Abgleich der Grenzwerte), `tests/derivate_pruefskript.py`, pytest-Tests für beide.
- Abschlussprüfung durch einen unabhängigen Reviewer: keine kritischen Befunde; sechs wichtige Befunde behoben (u. a. gleiche Regel für Aussagen mit Rolle in Schreib- und Prüf-Skill, Prüfung nur in frischem Kontext, vollständige Testeingabe).
- Zweite unabhängige Prüfung nach 2.0: wichtige Befunde behoben (u. a. Zahlwort-Regel enger gefasst, Wortzählung des Prüfskripts beim Elektroplaner korrigiert, Begründungsprüfung und Regeln zu „laut Quelle“ in 2.0). Kette mit 2.0 getestet.

## 2.0 – 07.12.2026

Neuausrichtung auf Projekt-Testimonials.

- Ausgabe in zwei Ebenen: oben drei Webtexte als Testimonial, darunter ein interner Prüfteil (Faktenblatt, Einordnung, fehlende Angaben, Prüfprotokoll, Zusatzprüfungen).
- Personas: neuer Abschnitt „Wirkungsziele des Testimonials“; Tonalität, No-Gos, Aufbau und Checklisten. Weiterhin genau 7 Checklistenpunkte je Persona, Längen unverändert (Elektroplaner: 150–250 Wörter Webtext ohne Projektdaten).
- Hersteller- und Produktnamen aus dem Projekttext, sonst `[Hersteller]`/`[Produktname]`; Faktenblatt mit Feld „Leuchtenhersteller“ (B) und Spalte „Produktname“ (D).
- Grundregel 4 neu: Aussagen aus Feld K, Feld I und als „laut Quelle“ gekennzeichnete Angaben nur mit Rolle. Neue Grundregel zu Ton und Spitzenaussagen. Referenzwerte nur im Prüfteil.
- Neue Zusatzprüfung „Rollenprüfung“ nach Lauf 4: Lauf 4 übernahm in 02 und 03 als „laut Quelle“ markierte Angaben ohne Rolle; Lauf 5 behebt das.
- Testeingaben: `[Hersteller]` als Lieferant ergänzt. `tests/pruefskript.py` erkennt Webtexte (2.0) und Varianten (1.2).
- Nach der zweiten unabhängigen Prüfung: neue Zusatzprüfung „Begründungsprüfung“ (keine erfundenen Gründe, keine Zuschreibung von Entscheidungen, Ziele bleiben Ziele); Zahlwörter wörtlich ins Faktenblatt; „laut Quelle“ nur, wo die Quelle selbst zuschreibt oder eine Wirkung ohne Messwert behauptet; Checklistenpunkt zum Herstellerbeitrag `entfällt`, wenn das Faktenblatt keinen Beitrag belegt; Elektroplaner mit Block „Projektdaten auf einen Blick“. Neue Testeingabe 05 (dünne Quelle).
- Lauf 6 (volle Regression, alle fünf Eingaben): Soll erfüllt.

## 1.2 – 02.12.2026

- Architekt: Auswahlregel für technische Angaben. Nur Angaben, die die Wirkung im Raum erklären; Steuerungs-, Anschluss- und Betriebsdaten gehören zum Elektroplaner.
- Elektroplaner: Prüffragen ohne Referenz beginnen nur dann mit „ja“ oder „nein“, wenn die Frage so gestellt ist und die Quelle sie ganz beantwortet.
- Prüfprotokoll: Auslegung von Checklistenpunkt 5 des Elektroplaners für Prüffragen ohne Referenz.
- Testlauf 3: alle Soll-Punkte erfüllt. Nachtrag 03.12.2026: Statuszeile der drei Personas, Gegencheck mit Vertrieb und Fachberatung ohne Änderungswünsche; kein neuer Testlauf.

## 1.1 – 02.12.2026

- Elektroplaner: zwei Zeilenformen für die Einordnung (mit und ohne Referenz-ID), Tabelle der Einordnungen, fester Satz bei fehlenden Kennwerten.
- Architekt: ohne Zwischenüberschriften; Definition „technische Angabe“.
- Faktenblatt: Spalte „Art“ definiert, Abschnitt D mit eigenen Spalten, Zusatzzeilen erlaubt, Regel für das Land.
- Auslandshinweis gilt, wenn nicht ausdrücklich Deutschland im Faktenblatt steht.
- Gebäudenamen werden auch dann übernommen, wenn sie einen Firmennamen enthalten.
- Wortzahl für Architekt und Lichtplanerin als Zusatzprüfung unter dem Protokoll.
- `references/prueffragen.md`: R-O3 als deutsche Empfehlung markiert.

## 1.0 – 02.12.2026

- Erste Fassung: Faktenblatt, drei Varianten, drei Prüfprotokolle.
- Personas, Prüffragen, Begriffsliste und Feldliste aus der Konzeptphase übernommen. Verweise an den Skill-Ordner angepasst, Klarname und Herstellername aus den Referenzdateien entfernt.
