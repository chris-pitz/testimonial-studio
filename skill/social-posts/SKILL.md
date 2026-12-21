---
name: social-posts
description: Verwenden, wenn aus einem Beleuchtungs-Referenzprojekt LinkedIn- oder Social-Media-Posts je Zielgruppe (Architekt, Elektroplaner, Lichtplanerin) entstehen sollen. Eingabe ist die Ausgabe des Skills projektbericht-varianten (Faktenblatt und Persona-Texte). Auslöser sind z. B. „LinkedIn-Post zum Referenzprojekt“, „Social-Posts je Persona“, „Post für Architekten schreiben“.
---

# Social-Posts

Dieser Skill schreibt aus dem Faktenblatt und den Persona-Texten eines Referenzprojekts je gewählter Persona einen LinkedIn-Post. Er prüft nicht selbst; dafür gibt es den Skill `derivate-pruefung`.

Version 0.1.0 · Stand 07.12.2026

## Dateien

| Datei | Wofür |
|---|---|
| `references/kanal-linkedin.md` | Aufbau eines Posts, Ton und Schwerpunkt je Persona |
| `references/grenzen.md` | Alle Grenzwerte (Zeichen, Hook, Hashtags) und weitere Vorgaben |

Lies beide Dateien vollständig, bevor du schreibst.

## Grundregeln

Diese Regeln gehen jeder Stilvorgabe und den Grenzwerten in `references/grenzen.md` vor.

1. **Fakten nur aus dem Faktenblatt.** Jede Zahl, jede Leuchtenart, jede Wirkung im Post steht im Faktenblatt. Die Persona-Texte liefern Ton, Schwerpunkt und Wirkungsziele, aber keine zusätzlichen Fakten.
2. **Nichts ableiten.** Keine Rechnungen (Summen, Gesamtleistung aus Stückzahl × Leistung, lm/W, Umrechnungen), keine Schätzungen. Ein Wert „je Leuchte“ bleibt ein Wert je Leuchte und wird nicht zum Wert der Anlage.
3. **Fehlendes bleibt weg.** Was im Faktenblatt „nicht angegeben“ ist, kommt im Post nicht vor. Kein „nicht angegeben“, keine Referenzwerte, kein „(Referenzwert ungeprüft)“ im Post.
4. **Aussagen mit Rolle.** Drei Arten von Angaben stehen nur als Aussage einer Rolle oder der Quelle („laut Projektbericht“, „nach Aussage der Innenarchitektur“), nie als Tatsache des Posts: (a) werbliche Aussagen aus Feld K, (b) Aussagen von Beteiligten aus Feld I, (c) Angaben, die das Faktenblatt selbst mit „laut Quelle“, „laut Projektbericht“, „laut Projekttext“ oder „ohne Messwert“ kennzeichnet. Das gilt auch für Begründungen („deshalb“, „weil“), die das Faktenblatt als „laut Projekttext“ kennzeichnet: Sie stehen nur mit Rolle oder gar nicht, auch im Hook. Andere qualitative Angaben des Faktenblatts (Art „qualitativ“) dürfen als Tatsache stehen. Im Zweifel weglassen.
5. **Spitzenaussagen** („die effizienteste“, „die erste“, „nur mit X möglich“) nur, wenn das Faktenblatt sie außerhalb von Feld K belegt. Begeisterung im Ton ist erlaubt.
6. **Namen.** Der Hersteller erscheint mit dem Namen aus dem Projekttext oder als `[Hersteller]`. Planungsbüros, Bauherrschaft und Personen nur als Rolle. Den Gebäude- oder Ortsnamen so übernehmen, wie er im Faktenblatt steht. Offene Standards (DALI, DALI-2, Bluetooth, LEED, IP, IK, Tunable White) bleiben stehen.
7. **Lichtkonzept.** Das Konzept gehört der Rolle, die das Faktenblatt als Lichtplanung nennt (Feld B). Nennt es keine, wird das Konzept niemandem zugeschrieben, auch nicht dem Hersteller oder der Architektur. Der Hersteller ist nie Planer.
8. **Sprache:** Deutsch.

## Ablauf

1. **Eingabe prüfen.** Die Eingabe braucht einen Abschnitt `# Faktenblatt`. Fehlt er, bitte um die Ausgabe von `projektbericht-varianten` und schreibe nichts. Gibt es nur einen Projekttext, verweise auf `projektbericht-varianten` (oder den Start-Skill `referenz-paket`) und schreibe nichts.
2. **Personas bestimmen.** Gewählt sind die Personas, die der Nutzer nennt. Nennt er keine oder „alle“, schreibe für alle drei: Architekt, Elektroplaner, Lichtplanerin, in dieser Reihenfolge.
3. **Je Persona den Post schreiben** nach `references/kanal-linkedin.md`.
4. **Grenzen selbst nachzählen.** Zähle die Zeichen von Hook und Text und die Hashtags. Liegt ein Wert außerhalb von `references/grenzen.md`, überarbeite den Post, bevor du ihn ausgibst. Gibt das Faktenblatt nicht genug her, um `post_min` ohne Füllsätze zu erreichen, gib den kürzeren Post aus. Erfinde nichts und strecke nicht mit Wiederholungen.
5. **Dünne Quelle erkennen.** Eine dünne Quelle liegt vor, wenn (a) ein Post unter `post_min` bleibt oder (b) das Faktenblatt keinen Beitrag des Herstellers belegt (z. B. nicht sagt, dass die Leuchten von ihm stammen). Dann erscheint nach den Posts der Block „Dünne Quelle“ (siehe Ausgabe).
6. **Ausgeben** im festen Format unten.
7. **Antwort auf den Block „Dünne Quelle“:**
   - „Mehr Text“: Bitte um den zusätzlichen Projekttext. Daraus entsteht mit `projektbericht-varianten` ein neues Faktenblatt; erst dann schreibst du die Posts neu. Schreibe nie aus dem nachgereichten Text direkt, ohne neues Faktenblatt.
   - „So belassen“: Die Posts bleiben unverändert. Wiederhole sie nicht.

## Ausgabe

Je Persona, ohne weiteren Text dazwischen:

```
# Social-Post <Architekt|Elektroplaner|Lichtplanerin>
## Hook
<Hook>
## Text
<Text>
## Hashtags
<Hashtags, durch Leerzeichen getrennt>
## Bildvorschlag
<ein Satz oder „entfällt“>
```

Nur bei dünner Quelle (Ablauf Schritt 5) folgt nach dem letzten Post dieser Block, mit den zutreffenden Gründen je Persona:

```
**Dünne Quelle:** <Persona>: <unter der Mindestlänge (<Zeichen> von <post_min> Zeichen) | kein Beitrag des Herstellers belegt>.
Wie möchtest du weitermachen?
- **Mehr Text:** Füge weiteren Projekttext ein. Daraus entsteht ein neues Faktenblatt, dann schreibe ich die Posts neu.
- **So belassen:** Die Posts bleiben, wie sie sind. Die Prüfung meldet dann voraussichtlich Punkt 6 (Länge).
```

Bietet die Umgebung eine Auswahl zum Anklicken, stelle die beiden Optionen so zur Wahl.

Am Ende einmal der Satz: „Diese Posts sind Entwürfe. Vor der Veröffentlichung prüft sie derivate-pruefung in einem neuen Chat und danach ein Mensch.“
