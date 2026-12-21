# Prüfpunkte für Derivate

> Stand 07.12.2026. Gilt für jeden Derivattyp. Die Punkte 1–5 und 7 sind für alle Derivate gleich, Punkt 6 nimmt die Grenzwerte des Derivattyps.

## Die sieben Punkte

### 1. Zahlen belegt

Jede Zahl im Text steht im Faktenblatt; Zahlen mit technischer Einheit (W, lm, K, lx, °, %, cm, m, UGR, IP, IK) mit derselben Einheit. Dazu zählen Kennwerte, Jahreszahlen, Stückzahlen und Zahlen in Hashtags oder Namen (z. B. „DALI-2“, „#Projekt2026“). Zahlwörter („zwei Unternehmen“, „drei Büros“) zählen ebenfalls. Ein Zahlwort ist auch belegt, wenn der Text die abgezählten Dinge im selben Satz einzeln aufzählt und jedes davon im selben Feld des Faktenblatts steht (z. B. „drei Aufgaben: die Architektur zeigen, die Nutzung unterstützen und Atmosphäre schaffen“, wenn Feld C diese drei nennt). Der Beleg nennt dann das Feld. Ein Zahlwort, das Zeilen oder Felder zusammenzählt, ohne sie im Satz aufzuzählen (z. B. „fünf Leuchtentypen“ aus den Zeilen von Abschnitt D), ist eine Summe und `nicht erfüllt`.

- `erfüllt`: Jede Zahl hat eine Fundstelle. Der Beleg nennt je Zahl das Feld (z. B. „3500 K → E, Lichtfarbe“).
- `nicht erfüllt`: Eine Zahl fehlt im Faktenblatt, ist dort „nicht angegeben“, ist errechnet (Summe, Produkt, lm/W, Umrechnung) oder ist aus einem Leuchtenwert zu einem Wert der Anlage gemacht.
- Enthält der Text keine Zahl: `erfüllt`, Beleg „keine Zahlen“.

### 2. Namen

Erlaubt sind nur: Name des Herstellers und seiner Produkte (oder die Platzhalter `[Hersteller]`, `[Produktname]`), Name des Gebäudes oder Ortes, Städte und Viertel, offene Standards (z. B. DALI, DALI-2, Bluetooth, LEED, IP- und IK-Schutzarten, Tunable White).

- `nicht erfüllt`: Ein Planungsbüro, die Bauherrschaft, ein anderes Unternehmen oder eine Person steht mit Namen im Text, auch mit Titel oder als Hashtag.

### 3. Spitzenaussagen

Prüfbare Spitzenaussagen sind z. B. „die effizienteste“, „die erste“, „einzigartig in Europa“, „nur mit X möglich“, „die beste“.

- `erfüllt`: Keine Spitzenaussage, oder jede steht so im Faktenblatt (nicht in Feld K).
- `nicht erfüllt`: Eine Spitzenaussage ist nicht oder nur in Feld K belegt.
- Nennt der Text eine Spitzenaussage aus Feld K ausdrücklich als Aussage einer Rolle oder der Quelle („laut Projektbericht …“), ist sie keine Tatsachenbehauptung; dann bewertet Punkt 4 sie, nicht Punkt 3.

Begeisterung im Ton ohne prüfbare Behauptung („ein Ort, an dem Licht und Raum zusammenfinden“) ist keine Spitzenaussage.

### 4. Werbliche Aussagen der Quelle

Drei Arten von Angaben stehen nur als Aussage einer Rolle oder der Quelle („laut Projektbericht“, „nach Aussage der Innenarchitektur“), nie als Tatsache des Textes: (a) werbliche Aussagen aus Feld K, (b) Aussagen von Beteiligten aus Feld I, (c) Angaben, die das Faktenblatt selbst mit „laut Quelle“, „laut Projektbericht“, „laut Projekttext“ oder „ohne Messwert“ kennzeichnet. Andere qualitative Angaben des Faktenblatts (Art „qualitativ“, z. B. die Ausgangslage vor einer Sanierung) dürfen als Tatsache stehen. Dieselbe Regel steht in `social-posts`, Grundregel 4.

- `nicht erfüllt`: Eine solche Aussage steht ohne Rolle oder Quellenhinweis als Tatsache im Text.
- Steht keine solche Aussage im Text: `erfüllt`.

### 5. Zuschreibung des Lichtkonzepts

- Nennt das Faktenblatt eine Lichtplanung (Feld B), gehört das Lichtkonzept dieser Rolle.
- Nennt es keine, wird das Konzept niemandem zugeschrieben.
- Nie dem Hersteller, seiner Fachberatung oder seinem Vertrieb, nie der Architektur, wenn sie nicht als Lichtplanung genannt ist.

- `nicht erfüllt`: Der Text schreibt das Konzept einer falschen Rolle zu, oder einer Rolle, obwohl keine Lichtplanung angegeben ist.
- `erfüllt`: Zuschreibung richtig, oder der Text spricht nicht vom Konzept und schreibt es auch niemandem falsch zu.

### 6. Länge und Grenzen

Grenzwerte des Derivattyps aus der Tabelle unten. Zeichen inklusive Leerzeichen zählen, ohne Markdown-Zeichen. Nicht schätzen.

- `nicht erfüllt`: Ein Wert liegt außerhalb der Grenze, oder eine weitere Vorgabe ist verletzt (z. B. Emoji, Link). Der Beleg nennt den gezählten Wert und die Grenze.
- `entfällt`: Für den Derivattyp gibt es noch keine Grenzwerte.

### 7. Keine Lücken- oder Referenzhinweise

Der veröffentlichbare Text enthält keine Hinweise wie „nicht angegeben“, „laut Quelle unbekannt“, keine Referenzwerte aus Normen oder Empfehlungen und keine Formulierung „(Referenzwert ungeprüft)“.

- `nicht erfüllt`: Ein solcher Hinweis steht im Text.

## Grenzwerte je Derivattyp

### Social-Post

Quelle: `social-posts/references/grenzen.md`. Bei jeder Änderung dort diese Tabelle mitziehen; das Bauskript bricht ab, wenn beide abweichen.

| Schlüssel | Wert |
|---|---|
| post_min | 600 |
| post_max | 1300 |
| hook_max | 200 |
| hashtags_min | 3 |
| hashtags_max | 5 |

- `post_min`, `post_max`: Zeichen für Hook und Text zusammen, ohne Hashtags und Bildvorschlag
- `hook_max`: Zeichen des Hooks
- `hashtags_min`, `hashtags_max`: Zahl der Hashtags
- Weitere Vorgaben: keine Emojis, kein Link im Post, Bildvorschlag ein Satz oder „entfällt“

### Pressemitteilung, Newsletter-Teaser

Noch keine Grenzwerte. Punkt 6 `entfällt`.
