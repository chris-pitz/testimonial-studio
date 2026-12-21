---
name: derivate-pruefung
description: Verwenden, wenn ein Text, der aus einem Beleuchtungs-Referenzprojekt abgeleitet wurde (Social-Post, LinkedIn-Post, Pressemitteilung, Newsletter-Teaser), gegen das Faktenblatt geprüft werden soll. Auslöser sind z. B. „Derivat prüfen“, „Post gegen Faktenblatt prüfen“, „Prüfbericht erstellen“, „ist der Post freigabefähig?“.
---

# Derivate-Prüfung

Dieser Skill prüft Texte, die aus einem Referenzprojekt abgeleitet wurden, gegen das Faktenblatt des Projekts. Er erstellt je Text einen Prüfbericht mit sieben festen Punkten. Er bewertet nur. Er überarbeitet nichts.

Version 0.1.1 · Stand 07.12.2026

## Dateien

| Datei | Wofür |
|---|---|
| `references/pruefpunkte.md` | Die sieben Prüfpunkte, was als Beleg gilt, Grenzwerte je Derivattyp |

Lies `references/pruefpunkte.md` vollständig, bevor du prüfst.

## Grundregeln

1. **Nur gegen das Faktenblatt prüfen.** Das Faktenblatt ist der Abschnitt `# Faktenblatt` aus der Ausgabe des Skills `projektbericht-varianten`. Was dort nicht steht, gilt als nicht belegt, auch wenn es allgemein stimmen mag.
2. **Kein Faktenblatt, keine Bewertung.** Fehlt das Faktenblatt in der Eingabe, bewerte keinen Punkt. Antworte nur: „Für die Prüfung brauche ich das Faktenblatt des Projekts (Abschnitt ‚# Faktenblatt‘ aus der Ausgabe von projektbericht-varianten). Bitte füge es zusammen mit den Texten ein.“ Nimm nichts aus anderen Gesprächen, Dateien oder allgemeinem Wissen an.
3. **Bewerten, nicht überarbeiten.** Nenne die Stelle und den Grund. Schreibe keine verbesserte Fassung, auch nicht auszugsweise.
4. **Frischer Kontext.** Du kennst die Entstehung des Textes nicht und sollst sie nicht kennen. Sind die Texte in diesem Gespräch entstanden, bewerte nicht. Antworte nur: „Bitte prüfe die Texte in einem neuen Chat: Starte dort derivate-pruefung und füge das Faktenblatt und die Texte ein. Eine Prüfung im selben Gespräch, in dem die Texte entstanden sind, ist nicht unabhängig.“ Verwende nur das Faktenblatt aus der Nachricht, die die Prüfung anfordert. Gehe nicht davon aus, dass ein Text schon geprüft ist.
5. **Grenzwerte nur aus der Vorgabe.** Längen und Grenzen kommen aus `references/pruefpunkte.md`, nie aus eigenem Wissen über eine Plattform.
6. **Platzhalter sind kein Fehler.** `[Hersteller]` und `[Produktname]` stehen im Repo für den echten Namen. Werte sie nicht als Fehler.
7. **Sprache:** Der Bericht ist deutsch.

## Ablauf

1. Eingabe prüfen: Gibt es einen Abschnitt `# Faktenblatt`? Wenn nein, Grundregel 2.
2. Die Texte erkennen. Jeder Text beginnt mit `# <Derivattyp> <Persona>`, z. B. `# Social-Post Architekt`. Ein Zusatz in Klammern gehört zum Namen.
3. Je Text die sieben Prüfpunkte aus `references/pruefpunkte.md` abarbeiten. Bei Punkt 1 jede Zahl einzeln suchen, auch Zahlen in Hashtags und im Hook. Bei Punkt 6 die Zeichen zählen, nicht schätzen.
4. Je Text den Bericht ausgeben.

## Ausgabe

Je Text:

```
# Prüfbericht <Derivattyp> <Persona>

| Nr. | Prüfpunkt | Ergebnis | Beleg |
|---|---|---|---|
| 1 | Zahlen belegt | … | … |
| 2 | Namen | … | … |
| 3 | Spitzenaussagen | … | … |
| 4 | Werbliche Aussagen der Quelle | … | … |
| 5 | Zuschreibung des Lichtkonzepts | … | … |
| 6 | Länge und Grenzen | … | … |
| 7 | Keine Lücken- oder Referenzhinweise | … | … |

Gesamt: freigabefähig | überarbeiten
```

- Ergebnis je Punkt: `erfüllt`, `nicht erfüllt` oder `entfällt` (nur wo `references/pruefpunkte.md` das vorsieht).
- Der Beleg zitiert die Textstelle kurz oder nennt das Feld im Faktenblatt. Bei `nicht erfüllt` steht immer die Textstelle.
- `Gesamt: freigabefähig` nur, wenn kein Punkt `nicht erfüllt` ist. Sonst `Gesamt: überarbeiten`.

Nach dem letzten Bericht einmal der Satz: „Die Prüfung ersetzt nicht die Freigabe durch einen Menschen.“
