# Betrieb und Pflege der Referenz-Kette

> Stand 21.12.2026 (vorher 07.12.2026). Alle Rollen sind neutral benannt. Abschnitt 9 trennt klar, was umgesetzt ist und was Konzept bleibt.

## 1. Ausgangslage

- **Nutzerkreis:** das Marketing-Team, rund 10 Personen
- **Heute:** Es gibt keine zielgruppengerechten Fassungen von Projektberichten und keine abgeleiteten Texte je Zielgruppe für weitere Kanäle.
- **Personas:** Die Kern-Personas pflegt das Marketing (digitale Projekte) zentral. Länder können daraus eigene Ableitungen erzeugen.
- **KI im Unternehmen:** Freigegeben ist Microsoft 365 Copilot, nicht Claude.
- **Freigabeprozess für Projektberichte:** nicht fest geregelt

## 2. Plattform

- **Entwicklung und Test:** in Claude, damit das Werkzeug für die Prüfung offen zugänglich ist.
- **Format:** offener Agent-Skills-Standard (SKILL.md mit Begleitdateien), ohne Skripte und ohne Werkzeuge einer bestimmten Plattform. Komfortfunktionen von Claude (Auswahl zum Anklicken, Prüf-Agent mit eigenem Kontext) sind optional; ohne sie fragt `referenz-paket` als Text und gibt für die Prüfung einen Übergabeblock für einen neuen Chat aus.
- **Pakete:** `werkzeuge/paket_bauen.py` baut je Skill eine ZIP und das Claude-Plugin `testimonial-studio`.
- **Zielplattform im Unternehmen:** Microsoft 365 Copilot. Laut Microsoft-Dokumentation (Stand Dezember 2026) nimmt Copilot Chat persönliche Skills als SKILL.md oder ZIP an; Copilot Cowork nimmt Pakete aus mehreren Skills als Plugin an, muss aber vom Admin aktiviert werden; verteilt wird über das Microsoft 365 Admin Center.
- **Stand des Tests in Copilot:** nicht getestet, im Backlog. Erster Schritt: die ZIPs von `social-posts` und `derivate-pruefung` als persönliche Skills hochladen und eine Testeingabe laufen lassen.
- **Folge:** Copilot nutzt ein anderes Sprachmodell. Vor dem Einsatz laufen die Testeingaben dort erneut (Abschnitt 4).

## 3. Rollen und Verantwortung

| Rolle | Aufgabe |
|---|---|
| Skill-Verantwortung (Marketing, digitale Projekte) | pflegt Skills, Kern-Personas, Prüffragen, Begriffsliste, Grenzwerte und Referenzwerte; vergibt Versionen; führt Regressionstests durch |
| Fachberatung Lichtplanung | gibt Referenzwerte und Begriffsliste fachlich frei; prüft Texte im Pilot |
| Vertrieb (je ein Ansprechpartner für Architektur- und Elektroplanungsbüros) | prüft, ob die Personas zur Praxis passen (Gegencheck) |
| Redaktion (Marketing-Team) | erstellt Webtexte und Derivate mit den Skills, prüft sie und meldet Fehler |
| Rechtliche Freigabe (offen, zu benennen) | gibt Werbeaussagen vor der Veröffentlichung frei |
| IT | gibt Skills und Plugins in Copilot frei |
| Marketingleitung | entscheidet nach dem Pilot über die Einführung |
| Länder-Marketing (Ausblick) | pflegt Länder-Ableitungen der Personas; gibt Übersetzungen frei (wenn gebaut) |

## 4. Pflege

**Was wird gepflegt und wann?**

| Inhalt | Anlass | Freigabe |
|---|---|---|
| Kern-Personas | Überarbeitung der Marketing-Personas | Skill-Verantwortung, Gegencheck Vertrieb |
| Prüffragen | neue Kategorie oder Rückmeldung aus der Redaktion | Skill-Verantwortung |
| Referenzwerte | Normänderung, spätestens jährliche Durchsicht | Fachberatung Lichtplanung |
| Begriffsliste | Rückmeldung aus Prüfprotokollen | Fachberatung Lichtplanung |
| Grenzwerte Social-Posts | Rückmeldung aus der Redaktion oder Änderung bei LinkedIn | Skill-Verantwortung; nur in `skill/social-posts/references/grenzen.md` ändern und die Kopie in `skill/derivate-pruefung/references/pruefpunkte.md` mitziehen (das Bauskript bricht sonst ab) |
| Neue Derivate | Ausbau der Kette | Skill-Verantwortung; neuer Skill-Ordner, Zeile in `skill/referenz-paket/references/optionen.md` auf „verfügbar“, Plugin-Version erhöhen |

**Wie wird gepflegt?**
- Jede Änderung bekommt eine Versionsnummer und einen Eintrag im Änderungsprotokoll (`CHANGELOG.md`).
- Vor jeder neuen Version laufen die Testeingaben erneut, jede in einer frischen Sitzung. Die Ausgabe wird mit dem Soll verglichen und mit den Prüfskripten nachgezählt (Regressionstest, siehe `tests/README.md`). Erst dann wird neu verteilt.
- Referenzwerte mit dem Status „zu prüfen“ bleiben im Prüfteil als ungeprüft gekennzeichnet, bis die Fachberatung sie bestätigt.

**Länder-Ableitungen (Ausblick):** Eine Länder-Persona ist eine eigene Datei mit derselben Struktur wie die Kern-Persona. Das Land darf Steckbrief, Tonalität und Beispiele anpassen. Checkliste, Prüffragen und die Regel „keine erfundenen Fakten“ bleiben unverändert. Wie ein Klon für ein Land gebaut wird (Konzept, nicht getestet): `docs/klon-bauen.md`. Ein eigener Schreib-Agent ist dafür nicht vorgesehen.

## 5. Freigabe eines Textes (Vorschlag)

Weil es keinen festen Prozess gibt, gilt für den Pilot dieser Ablauf:

1. Die Redaktion startet `referenz-paket` mit dem Projekttext und wählt Derivate und Personas.
2. Jedes Derivat wird mit `derivate-pruefung` in frischem Kontext geprüft: im Plugin über den Prüf-Agenten, sonst in einem neuen Chat mit dem Übergabeblock. Nie im selben Chat, in dem die Texte entstanden sind; der Prüf-Skill lehnt das ab.
3. Die Redaktion prüft Webtexte und Derivate gegen das Faktenblatt und die Prüfberichte. Bei Längen nahe einer Grenze zählt `tests/derivate_pruefskript.py`, nicht das Modell (die Modellzählung wich in Tests um bis zu rund 7 % ab).
4. Die Fachberatung prüft fachlich: im Pilot jeden Text, danach als Stichprobe.
5. Die rechtliche Freigabe prüft Werbeaussagen.
6. Das Marketing gibt frei und veröffentlicht nur den Webtext bzw. das Derivat, nie den internen Prüfteil.

### 5.1 Kennzeichnung und redaktionelle Verantwortung

Die KI-Verordnung (Art. 50 Abs. 4) verlangt einen Hinweis auf KI-Erzeugung nur bei veröffentlichten Texten, die die Öffentlichkeit über Angelegenheiten von öffentlichem Interesse informieren sollen, und auch dann nicht, wenn der Text von einem Menschen geprüft wurde und eine Person die redaktionelle Verantwortung trägt. Die Texte dieser Kette sind Referenz- und Produktkommunikation. Die Skills erzeugen deshalb Entwürfe; die menschliche Freigabe (Schritte 3–6 oben) ist die redaktionelle Kontrolle. Damit sie als solche nachweisbar ist, setzt die freigebende Person vor jeder Veröffentlichung ein Häkchen:

> ☐ Ich habe diesen Text inhaltlich geprüft, wo nötig geändert und übernehme die redaktionelle Verantwortung für die Veröffentlichung.

Das Häkchen mit Name und Datum steht dort, wo die Freigabe ohnehin festgehalten wird (Freigabe-Mail, Ticket oder Projektordner). Ein eigenes Protokoll gibt es nicht.

- Eine Kennzeichnung im veröffentlichten Text ist danach nicht vorgesehen. Die rechtliche Einordnung bestätigt die Rolle „Rechtliche Freigabe“ (Abschnitt 3); sie ist noch zu benennen.
- Übersetzungen (Ausbaustufe 2): Das Häkchen gilt je Sprachfassung. Eine maschinelle Übersetzung ohne eigene Freigabe deckt es nicht ab.
- Der interne Prüfteil und die Prüfberichte werden nie veröffentlicht.

Kein Text wird ohne menschliche Prüfung veröffentlicht. Die Tests belegen, warum: Das eingebaute Prüfprotokoll von `projektbericht-varianten` hat seine eigenen Fehler in keinem Lauf gefunden. `derivate-pruefung` in frischem Kontext fand alle eingebauten Testfehler, sah aber eine leichte Zuspitzung („erhalten“ statt „weitgehend erhalten“) nicht als Verstoß gegen einen seiner sieben Punkte.

## 6. Einführung in Stufen

| Stufe | Inhalt | Stand |
|---|---|---|
| 0 | `projektbericht-varianten` entwickeln und testen | umgesetzt, Version 2.1 (Tonalität überarbeitet) nach zehn Testläufen |
| 0b | Skill-Kette Ausbaustufe 1: Start, Social-Posts, Prüfung, Plugin | umgesetzt und getestet in Claude; Plugin 0.2.2 in Claude installiert und getestet, auch der Weg über den Prüf-Agenten |
| 1 | Test in Copilot (Backlog); IT-Freigabe für Skills und Plugins klären | geplant |
| 2 | Pilot mit 2–3 Personen aus dem Marketing-Team | geplant |
| 3 | Einführung für das Team mit kurzer Nutzungsanleitung | geplant, abhängig vom Pilot |
| 4 | Weitere Derivate: Pressemitteilung, Newsletter-Teaser, Übersetzung (mit Glossar in sechs Sprachen) | Konzept |
| 5 | Länder-Ableitungen der Personas | Ausblick |

## 7. Pilot

**Was ist der Pilot?** Ein Probelauf über 4 Wochen mit 2–3 Personen und echten Aufgaben, bevor das ganze Team die Skills bekommt.

**Aufgaben:** 5–10 echte Projektberichte, je mit Webtexten, Social-Posts und Prüfberichten

**Messgrößen** (Zielwerte vor Pilotstart mit der Marketingleitung festlegen):
- Zeit je Referenz-Paket einschließlich Durchsicht
- Anteil der Texte, die die Fachberatung ohne inhaltliche Korrektur freigibt
- Anzahl der Fehler, die `derivate-pruefung` nicht erkannt hat
- Rückmeldung der Redaktion: Würden Sie die Skills weiter nutzen?

**Vergleichswert:** Weil es heute keine Fassungen je Zielgruppe gibt, wird vor dem Pilot ein Text von Hand geschrieben und die Zeit gemessen.

**Entscheidung nach dem Pilot:** einführen, nachbessern und erneut testen, oder stoppen. Ein Stopp ist angezeigt, wenn die Fachberatung regelmäßig erfundene Fakten oder falsche Zuschreibungen findet.

## 8. Risiken und Gegenmaßnahmen

| Risiko | Gegenmaßnahme |
|---|---|
| Die Skills erfinden Fakten | Faktenblatt als Pflichtschritt, Zahlenabgleich, getrennte Prüfung in frischem Kontext, menschliche Freigabe |
| Das eingebaute Prüfprotokoll übersieht eigene Fehler | getrennter Prüf-Skill in frischem Kontext; Rollenprüfung als ausdrückliche Zusatzprüfung; Prüfskripte im Regressionstest; menschliche Durchsicht bleibt Pflicht |
| Werbliche Aussagen der Quelle erscheinen als Tatsache | Grundregel „Aussagen mit Rolle“ in allen Skills gleich; Rollenprüfung; rechtliche Freigabe |
| Dünne Quelle führt zu gestreckten oder erfundenen Texten | Grundregeln vor Grenzwerten; Block „Dünne Quelle“ mit den Optionen „Mehr Text“ und „So belassen“ |
| Referenzwerte sind falsch oder veraltet | nur im Prüfteil, Kennzeichnung „ungeprüft“, Freigabe durch Fachberatung, jährliche Durchsicht |
| Copilot liefert andere Ergebnisse als Claude | Regressionstest mit den Testeingaben vor dem Einsatz |
| IT gibt Skills in Copilot nicht frei | Skill-Inhalte als Anweisungen und Wissensdateien in einem Copilot-Agenten nutzen (nicht getestet) |
| Prüfung im selben Chat statt in frischem Kontext | `derivate-pruefung` bewertet nicht im Entstehungsgespräch; Nutzungsanleitung |
| Redaktion lehnt das Werkzeug ab oder vertraut ihm blind | Pilot mit Freiwilligen, Nutzungsanleitung mit klaren Grenzen, Pflicht zur Durchsicht |

## 9. Was umgesetzt ist und was Konzept bleibt

**Umgesetzt:**
- `projektbericht-varianten` 2.1: Testimonial-Webtexte und interner Prüfteil (seit 2.0), Tonalitätsdatei (seit 2.1); fünf Testeingaben. Protokolle: Version 1.0–1.2 (Läufe 1–3) in `tests/protokolle/`, Version 2.0 und 2.1 (Läufe 4–10) in `tests/protokolle/v2/`.
- Skill-Kette Ausbaustufe 1: `referenz-paket`, `social-posts`, `derivate-pruefung`, getestet mit Fehlerfällen, Soll-Dateien und Startfällen S1–S5; Social-Posts und Prüfberichte zu den Testeingaben 01–04 (`tests/protokolle/kette/`).
- Plugin `testimonial-studio` 0.2.2 gebaut (bis 0.1.0 `referenz-kette`; Skills im Plugin nummeriert 1 bis 4, die Nummern setzt das Bauskript); Bauskript und Prüfskripte mit automatischen Tests. Das Plugin ist in Claude installiert und getestet, auch der Weg über den Prüf-Agenten.

**Konzept:** Betrieb in Copilot, Pilot, Freigabeprozess, rechtliche Freigabe, weitere Derivate, Einführung im Team, Länder-Ableitungen. Diese Teile sind geplant, aber nicht erprobt.

## Quellen

- Microsoft Learn, Build skills for Microsoft 365 Copilot Chat: https://learn.microsoft.com/plugins/build-copilot-chat-skills
- Microsoft Learn, Cowork plugin development: https://learn.microsoft.com/en-us/microsoft-365/copilot/cowork/cowork-plugin-development
- Microsoft Support, Skills in Copilot erstellen und bearbeiten: https://support.microsoft.com/en-us/microsoft-365-copilot/create-edit-skills-copilot
