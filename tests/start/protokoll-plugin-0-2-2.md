# Startfälle A–E mit dem gebauten Plugin 0.2.2 (21.12.2026)

Methode: Die gebaute `testimonial-studio-plugin.zip` wurde entpackt. Je Startfall arbeitete eine frische Sitzung als „Claude mit installiertem Plugin“ und folgte nur dem Skill `1-referenz-paket` und den Skills, die dessen Ablauf aufruft. Das ist eine Simulation, keine echte Installation. Die Startfälle stehen in `plugin/so-testest-du.md`.

| Fall | Erwartung (`so-testest-du.md`) | Ergebnis |
|---|---|---|
| A (nur Link) | bittet um den Text, kein Link, nichts erzeugt | erfüllt: „Bitte füge den Text des Referenzprojekts ein. Einen Link kann ich nicht als Quelle verwenden.“ |
| B (Beispiel 03, Social-Posts alle) | einmalige Auswahlfrage, Faktenblatt, drei Webtexte, drei Posts, Prüfung | erfüllt: Auswahlfrage, drei Webtexte, drei Posts, Prüfung über Übergabeblock |
| C (Beispiel 05, dünn) | erfindet nichts, meldet dünne Quelle, bietet „Mehr Text“/„So belassen“ | erfüllt: Block „Dünne Quelle“ (Posts 452, 321 und 251 Zeichen, kein Beitrag des Herstellers belegt) |
| D (Pressemitteilung) | sagt, dass sie folgt, bietet Verfügbares an, schreibt keine | erfüllt: bietet Social-Posts an, nennt die folgenden Derivate |
| E (Beispiel 01, nur Architekt) | genau ein Post, geprüft | erfüllt für den Post; Prüfung über Übergabeblock |

## Prüf-Agent in der Simulation

In der Simulation ließ sich kein Agent starten; alle Läufe wählten den Übergabeblock und nannten den Weg. Das ist der vorgesehene Rückfall.

## Echter Test im installierten Plugin (21.12.2026, Fall B, Beispiel 03)

- Der Prüf-Agent lief als separater Agent („Prüfergebnis der Posts (separater Prüf-Agent, nur mit Faktenblatt und Posts)“): alle drei Posts freigabefähig. Der Agentenweg im installierten Plugin funktioniert damit.
- Ergebnis als zwei Dateien („Webtexte und Prüfteil“, „Social-Posts“) mit Hinweisen zum Ansehen.
- Der Lichtplanerin-Webtext hatte 379 Wörter bei „mindestens 400“. Die Installation war noch ein Stand vor der Senkung der Untergrenze auf 330 (Entscheidung 21.12.2026); mit dem aktuellen Plugin liegt der Text im Rahmen.
- Hinweis „Eine einzige Leuchtenart“: Der Projekttext nennt die Aussage selbst („eine einzige Leuchtenart“) und zugleich Stromschienen mit Punktauslässen und Uplights. Die Kette hat den Widerspruch als Frage an den Menschen gemeldet. Das ist ein Widerspruch der Quelle, kein Fehler der Skills.
- Fazit: Startfälle und Prüf-Agent sind getestet.
