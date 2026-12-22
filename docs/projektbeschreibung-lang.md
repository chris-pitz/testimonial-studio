# Projektbeschreibung (ausführliche Fassung): Referenz-Kette – Projektbericht-Varianten und Derivate

Eine Kurzfassung von etwa zwei Seiten liegt der Einreichung als Anhang bei.

Praxisprojekt der IHK-Weiterbildung „KI-Manager“ · Projektweg A (lauffähiges Werkzeug)
Stand: 22.12.2026 · `projektbericht-varianten` 2.1, Skill-Kette Ausbaustufe 1, Plugin 0.2.2
Zugang: öffentliches Repository https://github.com/chris-pitz/testimonial-studio (das fertige Plugin als ZIP unter „Releases“)

## Kurz gesagt

Eine Kette von KI-Skills macht aus dem Text über ein Beleuchtungsprojekt drei Webtexte als Testimonial für den Leuchtenhersteller, je einen für Architektur, Elektroplanung und Lichtplanung, und daraus LinkedIn-Posts je Zielgruppe. Jeder abgeleitete Text wird in einem frischen Kontext gegen ein Faktenblatt geprüft, bevor ein Mensch ihn freigibt. Die Skills laufen in Claude und sind mit fünf Testeingaben, präparierten Fehlerfällen und Startfällen geprüft. Gebündelt sind sie als Plugin, das in Claude installiert und getestet ist. Betrieb im Unternehmen, Pilot und Einführung sind als Konzept beschrieben, aber noch nicht erprobt.

## 1. Problem

Ich arbeite im Marketing (digitale Projekte) eines Leuchtenherstellers. Das Unternehmen veröffentlicht Berichte über Referenzprojekte, zum Beispiel über Kirchen, Museen, Büros und Plätze. Jeder Bericht erscheint heute in einer einzigen Fassung für alle Leser.

Die Leser suchen aber Verschiedenes:

- **Architekt:** Raumwirkung, Integration ins Gebäude, Design der Leuchten
- **Elektroplaner:** Kennwerte, Montage, Steuerung, Betrieb
- **Lichtplanerin:** Lichtkonzept und Lichttechnik

Zielgruppengerechte Fassungen und Ableitungen für weitere Kanäle von Hand zu schreiben, kostet Zeit. Deshalb gibt es sie bisher nicht. Dazu kommt ein Qualitätsrisiko: Beim Umschreiben schleichen sich leicht Zahlen oder Aussagen ein, die die Quelle nicht belegt. Ein Hersteller, der vor Fachplanern auftritt, kann sich das nicht leisten.

Ich habe 17 reale Projektseiten des Herstellers ausgewertet. Ergebnis: In den Quellen fehlen viele Angaben. Eine Lichtplanung nennen nur 7 von 17 Seiten, eine Beleuchtungsstärke 3, Stückzahlen 1. Eine KI, die solche Lücken „auffüllt“, würde schaden statt nützen.

## 2. Lösung

### Die Kette (umgesetzt)

```
Projekttext
  → referenz-paket (fragt: welche Derivate, welche Personas?)
  → projektbericht-varianten 2.1 (Faktenblatt, drei Webtexte, interner Prüfteil)
  → social-posts (je Persona ein LinkedIn-Post)
  → derivate-pruefung (frischer Kontext, sieben feste Prüfpunkte)
  → Freigabe durch einen Menschen
```

Jeder Skill ist ein Ordner nach dem offenen Agent-Skills-Standard: eine Ablaufbeschreibung (`SKILL.md`) und Begleitdateien. Die Skills nutzen keine Skripte und keine Werkzeuge einer bestimmten Plattform. Ein Bauskript packt sie einzeln als ZIP und gemeinsam als Plugin.

**projektbericht-varianten 2.1** arbeitet in vier Schritten:

1. **Eingabe prüfen:** Steht dort nur ein Link, bittet der Skill um den Text.
2. **Faktenblatt:** Er zieht alle Fakten aus dem Text und bestimmt die Projektkategorie. Fehlende Angaben markiert er als „nicht angegeben“, werbliche Aussagen und Aussagen von Beteiligten kennzeichnet er. Planungsbüros, Bauherrschaft und Personen erscheinen nur als Rolle; den Hersteller übernimmt er aus dem Text (im Repo als `[Hersteller]`).
3. **Drei Webtexte als Testimonial:** je ein Text für Architekt, Elektroplaner und Lichtplanerin, nur aus dem Faktenblatt. Jede Persona hat Wirkungsziele (perfekte Umsetzung, „will ich auch“, „brauche diese Leuchten“, Reputation), Länge, Aufbau, Ton und No-Gos. Der Hersteller ist genannt, sein Beitrag mit einem Fakt belegt, der Schluss lädt zum eigenen Projekt ein. Lücken und Referenzwerte stehen nicht im Webtext. Wortwahl, Satzbau und Schluss folgen einer Tonalitätsdatei mit zehn Regeln; der Schluss ist eine einladende Frage an die Leser, nie ein Befehl, und wechselt von Text zu Text. Grundregeln und Längen gehen dem Ton vor.
4. **Interner Prüfteil** (nicht zur Veröffentlichung): Faktenblatt, Einordnung der Angaben nach Prüffragen mit ungeprüften Referenzwerten, fehlende Angaben, Prüfprotokoll mit 7 Punkten je Persona, Zahlenabgleich, Namens-, Rollen- und Begründungsprüfung.

**social-posts** schreibt aus Faktenblatt und Webtexten je Persona einen LinkedIn-Post in festem Format und mit festen Grenzwerten. Gibt die Quelle zu wenig her, bietet er „Mehr Text“ (neues Faktenblatt) oder „So belassen“ an, statt aufzufüllen.

**derivate-pruefung** bewertet jedes Derivat mit sieben festen Punkten gegen das Faktenblatt: Zahlen, Namen, Spitzenaussagen, Aussagen mit Rolle, Zuschreibung des Lichtkonzepts, Grenzwerte, keine Lückenhinweise. Er überarbeitet nichts. Ohne Faktenblatt und im selben Gespräch, in dem die Texte entstanden sind, bewertet er nicht.

**referenz-paket** ist der Startpunkt: Er erkennt die Eingabe, fragt einmal nach Derivaten und Personas und sorgt für die Prüfung, im Plugin über einen eigenen Prüf-Agenten, sonst über einen Übergabeblock für einen neuen Chat. Pressemitteilung, Newsletter-Teaser und Übersetzung in sechs Sprachen sind im Menü als „folgt“ angelegt.

Feste Regeln gelten in allen Skills gleich: nichts erfinden, schätzen oder errechnen; keine Begründung und keine Entscheidung, die die Quelle keiner Rolle zuschreibt; Ziele bleiben Ziele; werbliche Aussagen nur mit Rolle („laut Projektbericht“); nie behaupten, ein Projekt erfülle eine Norm; das Lichtkonzept gehört der Lichtplanung, die der Text nennt, nie dem Hersteller.

### Grundlage: vorhandene Marketing-Personas

Grundlage sind die Marketing-Personas, die das Unternehmen bereits hat, für Architekt, Elektroplaner und Lichtplanerin. Ich habe sie für den Skill umgebaut. Bilder und Marketingteile habe ich gestrichen und Grafiken in Worte übersetzt. Neu dazugekommen sind fünf Dimensionen (Informationsbedarf, Lesesituation, Fachsprache und Ton, No-Gos, typische Fragen), Entscheidungskriterien, Wirkungsziele, Textvorgaben und eine Checkliste. Die Original-Personas liegen nicht im Repo. Die Namen in den Persona-Dateien sind fiktiv.

### Elektroplaner statt Bauherr

In der ersten Projektidee war der Bauherr die dritte Zielgruppe. Ich habe mich für den Elektroplaner entschieden und diese Wahl später noch einmal geprüft:

- Für den Bauherrn gibt es keine Marketing-Persona. Ich hätte sie erfinden müssen.
- Seine Kernfragen sind Kosten und Amortisation. Keine der 17 Projektseiten beantwortet sie mit Zahlen.
- Für den Elektroplaner gibt es eine Persona. Zu Steuerung und Montage enthält die Mehrheit der Quellen Angaben.

Bekannte Grenze: Die Kennwerte, die der Elektroplaner zuerst lesen will, fehlen in den meisten Quellen. Seine Projektdaten zeigen deshalb nur, was belegt ist; was fehlt, steht im Prüfteil.

### Bewusste Abweichung beim Architekten

Laut Marketing-Persona macht der Architekt das Lichtkonzept meist selbst. Im Skill gibt er es immer an die Lichtplanung ab. Ohne diese Regel würden sich die Fassungen für Architekt und Lichtplanerin überschneiden. Mit der Trennung liest der Architekt Licht als Teil der Architektur (Wirkung, Integration, Design) und die Lichtplanerin als Fachplanung.

### Vorgehen

1. **Quellen ausgewertet:** In 17 Projektseiten habe ich gezählt, welche Angaben wie oft vorkommen. Daraus ist die Feldliste des Faktenblatts entstanden.
2. **Personas umgebaut** und freigegeben.
3. **Prüffragen festgelegt**, je Kategorie und Persona, dazu eine Referenztabelle.
4. **Testeingaben geschrieben:** vier eigene, anonymisierte Texte für vier Kategorien und ein künstlicher, sehr dünner Text. Zu jedem Text habe ich vorab ein Soll festgelegt.
5. **Getestet:** Jede Eingabe lief in einer frischen Sitzung, die nur den Skill und die Eingabe sah, nie das Soll. Prüfskripte zählen Wörter und Zeichen und suchen Zahlen ohne Fundstelle; die Skripte selbst sind automatisch getestet.
6. **Nachgebessert:** Nach jeder Änderung liefen die Eingaben erneut (Regressionstest). Jede Änderung ist mit ihrer Ursache dokumentiert.
7. **Gegencheck** mit Vertrieb und Fachberatung (Version 1.2).
8. **Praxistest:** Ich habe Version 1.2 selbst genutzt. Ergebnis: fachlich korrekt, aber kein Werbetext. Daraus folgte Version 2.0 als Testimonial.
9. **Kette gebaut:** Konzept, Umsetzungsplan, Start-Skill, Social-Posts, Prüf-Skill und Plugin; zwei unabhängige Abschlussprüfungen durch einen frischen Reviewer, alle wichtigen Befunde behoben.
10. **Ton überarbeitet (Version 2.1):** Nach dem Praxistest sollten die Webtexte werblicher klingen. Aus sieben Projekt- und Kampagnenseiten eines Herstellers habe ich nur abstrahierte Tonmerkmale übernommen (keine Originaltexte), in einer eigenen Tonalitätsdatei festgehalten und mit Regressionsläufen abgesichert.

| Lauf | Version | Ergebnis gegen das Soll |
|---|---|---|
| 1 | 1.0 | 1 Punkt nicht erfüllt, 9 Abweichungen. Keine erfundene Zahl, kein errechneter Wert, keine falsche Zuschreibung |
| 2 | 1.1 | Alle Befunde aus Lauf 1 behoben. 1 neuer Fehler, 3 kleine Abweichungen |
| 3 | 1.2 | Alle Soll-Punkte in allen vier Testeingaben erfüllt |
| 4 | 2.0 | In zwei Eingaben standen Aussagen der Quelle ohne Rolle im Webtext. Neue Zusatzprüfung „Rollenprüfung“ |
| 5 | 2.0 | Beide Befunde behoben |
| 6 | 2.0 | Volle Regression nach der zweiten Abschlussprüfung, fünf Eingaben: Soll erfüllt, keine Zahl ohne Fundstelle |
| 7–9 | 2.1 | Neue Tonalitätsdatei, je Lauf fünf Eingaben: Zahlen, Längen, Rollen und Zuschreibung wie in 2.0 in Ordnung. Die Schlussformel wiederholte sich, danach wechselnde Angebotssätze. Die Lichtplanerin lag zweimal unter 400 Wörtern (382 und 337) |
| 10 | 2.1 | Untergrenze der Lichtplanerin auf 330 Wörter gesenkt (Entscheidung der Skill-Verantwortung). Lichtplanerin 335 und 347 Wörter, keine Zahl ohne Fundstelle |

Für `derivate-pruefung` habe ich Posts mit genau einem eingebauten Fehler präpariert (erfundener Kennwert, Personenname, unbelegter Superlativ, Konzept dem Hersteller zugeschrieben, zu langer Hook, Summe als Zahlwort) und einen fehlerfreien Post. Alle Fehler wurden gefunden, der fehlerfreie Post wurde freigegeben, ohne Faktenblatt lehnte der Skill die Bewertung ab. Nach der Umstellung auf 2.1 lief die Kette (Social-Posts und Prüfung) erneut mit allen fünf Eingaben: Sie fand einen echten Fehler (eine Begründung ohne Rolle in einem Post), danach habe ich zwei Skill-Regeln klargestellt. Die fünf Startfälle liefen in frischen Sitzungen wie erwartet; im installierten Plugin lief die Prüfung über den eigenen Prüf-Agenten.

## 3. Nutzen

### Durch die Tests belegt

- **Zielgruppengerecht:** In allen Testeingaben sind die drei Webtexte klar verschieden, wie im Soll beschrieben.
- **Faktentreu:** In Lauf 6 und in den Läufen mit der neuen Tonalität (7–10) enthält kein Webtext eine Zahl ohne Fundstelle, keine erfundene Begründung und keine Aussage der Quelle ohne Rolle. Bei der dünnen Quelle schreibt der Skill lieber kürzer, als etwas zu erfinden.
- **Getrennte Prüfung wirkt:** Das eingebaute Prüfprotokoll hat in keinem Lauf seine eigenen Fehler gefunden. Der getrennte Prüf-Skill in frischem Kontext fand alle eingebauten Fehler. Daraus folgt der Aufbau der Kette: schreiben und prüfen in getrennten Kontexten, danach ein Mensch.
- **Lücken werden sichtbar:** Der Prüfteil zeigt, welche Angaben fehlen. Die Redaktion weiß damit, was sie beim Projekt nachfragen muss.
- **Rückmeldung aus der Praxis:** Vertrieb und Fachberatung fanden Version 1.2 sehr hilfreich.

### Grenzen

- **Kein Text ohne Menschen:** Alle Texte sind Entwürfe. Auch der Prüf-Skill sieht leichte Zuspitzungen nicht immer als Verstoß.
- **Prüfung hängt am Faktenblatt:** Markiert das Faktenblatt zu viele Angaben als „laut Quelle“, prüft der Skill zu streng. Die Qualität des Faktenblatts bleibt Teil der Durchsicht.
- **Referenzwerte sind ungeprüft.** Eine Fachberatung hat sie noch nicht ausdrücklich bestätigt.
- **Eine Kategorie ist nur künstlich getestet:** „öffentliches Gebäude (innen)“ nur mit der dünnen Testeingabe.
- **Getestet nur in Claude.** Das Plugin ist dort installiert und getestet, auch der Prüf-Agent. Ein Test in der Zielplattform (Microsoft 365 Copilot) steht aus.

### Zeitaufwand

**[LÜCKE: Vergleichswert fehlt.** Wie lange dauert ein zielgruppengerechter Webtext von Hand? Das ist noch nicht gemessen. Geplant: einen Text von Hand schreiben und die Zeit messen. Dagegen steht die Zeit für einen Lauf der Kette, einschließlich Durchsicht.**]** Bis dahin mache ich keine Aussage zur Zeitersparnis.

## 4. Stand: umgesetzt und Konzept

| Stand | Inhalt |
|---|---|
| **Umgesetzt** | `projektbericht-varianten` 2.1 (Testimonial-Webtexte mit Tonalitätsdatei, interner Prüfteil), `referenz-paket`, `social-posts`, `derivate-pruefung`; Plugin 0.2.2 gebaut, in Claude installiert und getestet; Bauskript und Prüfskripte mit automatischen Tests; fünf Testeingaben, zehn Testläufe, Fehlerfälle und Startfälle (Beispielausgaben unter `beispiele/v2/`, Protokolle unter `tests/protokolle/` und `tests/start/`; die Soll-Dateien liegen im Entwicklungsprojekt, nicht im öffentlichen Repo); zwei unabhängige Abschlussprüfungen; Betriebskonzept als Dokument |
| **Konzept, nicht erprobt** | Betrieb in Microsoft 365 Copilot, Pilot, Freigabeprozess, rechtliche Freigabe, Einführung im Team, Ableitungen der Personas für einzelne Länder |
| **Geplant (Ausbaustufe 2)** | Pressemitteilung, Newsletter-Teaser, Übersetzung in EN-GB, EN-US, FR, ES, IT, NL |
| **Offen** | Praxistest 2.1, Gegencheck 2.1, Testeingabe mit echtem Projekt für „öffentliches Gebäude (innen)“, Bestätigung der Referenzwerte, Zeitmessung |

### Steuerung und Einführung (Konzept)

Zielplattform im Unternehmen ist Microsoft 365 Copilot. Laut Microsoft-Dokumentation nimmt Copilot Chat Skills nach demselben Standard an; Pakete aus mehreren Skills als Plugin muss die IT freigeben. Die Skills sind so gebaut, dass sie ohne Claude-Komfortfunktionen laufen: Ohne Unteraufträge gibt der Start-Skill einen Übergabeblock für die Prüfung in einem neuen Chat aus.

- **Rollen:** Eine Skill-Verantwortung im Marketing pflegt Skills, Personas und Grenzwerte und vergibt Versionen. Die Fachberatung Lichtplanung gibt Referenzwerte und Begriffsliste frei. Der Vertrieb prüft, ob die Personas zur Praxis passen. Eine rechtliche Freigabe für Werbeaussagen ist noch zu benennen. Die Marketingleitung entscheidet nach dem Pilot.
- **Pflege:** Jede Änderung bekommt eine Version. Vor jeder neuen Version laufen alle Testeingaben erneut.
- **Freigabe:** Jedes Derivat wird in frischem Kontext geprüft; kein Text wird ohne menschliche Prüfung veröffentlicht, der interne Prüfteil nie.
- **Redaktionelle Verantwortung:** Die Skills liefern Entwürfe. Vor jeder Veröffentlichung setzt die freigebende Person ein Häkchen („Ich habe den Text inhaltlich geprüft, wo nötig geändert und übernehme die redaktionelle Verantwortung“), mit Name und Datum an der ohnehin vorhandenen Freigabestelle. Das macht die menschliche Kontrolle nachweisbar. Die Texte sind Referenz- und Produktkommunikation; ob darüber hinaus eine Kennzeichnung nach Art. 50 Abs. 4 der KI-Verordnung nötig wäre, bestätigt die rechtliche Freigabe (noch zu benennen). Für Übersetzungen gilt das Häkchen je Sprachfassung.
- **Einführung in Stufen:** Test in Copilot, dann ein Pilot über 4 Wochen mit 2–3 Personen und 5–10 echten Projektberichten, danach das Team mit rund 10 Personen. Messgrößen sind die Zeit je Referenz-Paket, der Anteil der Texte ohne inhaltliche Korrektur und die Fehler, die die Prüfung übersehen hat. Findet die Fachberatung regelmäßig erfundene Fakten oder falsche Zuschreibungen, wird gestoppt.

Details stehen im Repo unter `docs/betrieb-und-pflege.md`.

## Anonymisierung

Die Skills und diese Beschreibung enthalten keine Personennamen und keine Namen von Planungsbüros oder Bauherrschaft. Das Unternehmen heißt hier „ein Leuchtenhersteller“, im Repo `[Hersteller]`. Beteiligte erscheinen nur als Rolle. Die Testeingaben sind selbst geschriebene Texte, die auf realen Projektseiten beruhen. Originaltexte liegen nicht im Repo. Eine Ausnahme ist im Repo offen benannt: Eine Testeingabe trägt einen Gebäudenamen, der einen Firmennamen enthält. Er bleibt nach bewusster Entscheidung stehen, weil er der eingeführte Name des Gebäudes ist.
