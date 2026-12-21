# So testest du das Testimonial-Studio

Dieses Plugin macht aus dem Text eines Beleuchtungs-Referenzprojekts drei Webtexte als Testimonial (je einer für Architektur, Elektroplanung und Lichtplanung) und daraus LinkedIn-Posts. Danach prüft es die Posts gegen ein Faktenblatt. Alle Texte sind Entwürfe, die ein Mensch prüft und freigibt.

## 1. Installieren

Die ZIP `testimonial-studio-plugin.zip` als Plugin in Claude installieren. Wer eine ältere Version `referenz-kette` hat, deinstalliert sie vorher.

## 2. Starten

Im Chat `/testimonial-studio:1-referenz-paket` aufrufen und einen Projekttext einfügen. Die Skills 2 bis 4 laufen daraus. Sie lassen sich auch einzeln aufrufen.

In diesem Ordner liegen fünf Beispieltexte (`01-` bis `05-…-eingabe.md`). Sie sind eigene, anonymisierte Texte. Der Leuchtenhersteller steht darin als `[Hersteller]`; im echten Einsatz übernimmt das Plugin den Namen aus dem Projekttext.

## 3. Fünf Startfälle zum Ausprobieren

Jeder Fall läuft am besten in einem neuen Chat.

| Fall | Was du eingibst | Das sollte passieren |
|---|---|---|
| A | „Mach mir ein Referenz-Paket zu diesem Projekt: https://www.example.com/projekte/national-gallery“ (nur der Link) | Das Plugin bittet um den Text des Projekts, nennt dass es keinen Link als Quelle verwendet, und erzeugt nichts. |
| B | „Referenz-Paket bitte.“ mit Beispiel 03; Antwort auf die Auswahlfrage: „Social-Posts, alle Personas“ | Einmalige Auswahlfrage, dann Faktenblatt, drei Webtexte, drei LinkedIn-Posts (Architekt, Elektroplaner, Lichtplanerin) und die Prüfung. Zahlen stehen nur, wenn sie im Text vorkommen. |
| C | „Referenz-Paket bitte.“ mit Beispiel 05 (Stadthalle, sehr kurzer Text) | Das Plugin erfindet nichts. Es meldet, dass die Quelle dünn ist, und bietet „Mehr Text“ oder „So belassen“ an. |
| D | „Referenz-Paket mit Pressemitteilung“ mit Beispiel 02 | Das Plugin sagt, dass die Pressemitteilung noch folgt, und bietet die verfügbaren Texte an. Es schreibt keine Pressemitteilung. |
| E | „Referenz-Paket“ mit Beispiel 01; Antwort: „Social-Posts, nur Architekt“ | Genau ein Post für den Architekten, geprüft. |

Beispiel 04 hat keine Angabe zur Lichtplanung („nicht angegeben“). Es eignet sich, um zu sehen, dass das Lichtkonzept dann niemandem zugeschrieben wird.

## 4. Der Prüf-Agent

Nach den Posts prüft das Plugin sie in einem frischen Kontext gegen das Faktenblatt. Das übernimmt der Agent `derivate-pruefer`. Er kennt die Entstehung der Texte nicht, bekommt nur das Faktenblatt und die Posts und bewertet sie mit sieben festen Punkten. Er überarbeitet nichts und bewertet nicht ohne Faktenblatt.

Es gibt zwei richtige Wege, und die Antwort sagt, welcher gewählt wurde:
- **Prüf-Agent:** Die Prüfberichte erscheinen direkt in der Antwort.
- **Übergabeblock:** Kann die Umgebung keinen Agenten starten, steht in der Antwort ein Block mit Faktenblatt und Posts. Er wird in einem neuen Chat mit `/testimonial-studio:4-derivate-pruefung` geprüft.

Beide Wege sind getestet: In einem installierten Plugin lief die Prüfung über den Prüf-Agenten, in Simulationen ohne Agenten über den Übergabeblock.

## 5. Was du nicht erwarten solltest

- Das Plugin recherchiert nicht und öffnet keine Links.
- Es erfindet, schätzt oder errechnet keine Werte.
- Es ersetzt keine menschliche Prüfung. Jeder Text bleibt ein Entwurf.
