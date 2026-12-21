---
name: referenz-paket
description: Startpunkt, wenn aus einem Beleuchtungs-Referenzprojekt mehrere Texte für Medien entstehen sollen (z. B. LinkedIn-Posts je Persona) und anschließend geprüft werden. Fragt, welche Derivate und Personas gebraucht werden, und ruft die passenden Skills auf. Auslöser sind z. B. „Referenz-Paket“, „Content-Paket zum Referenzprojekt“, „was kann ich aus dem Projekt machen?“.
---

# Referenz-Paket

Dieser Skill ist der Einstieg in die Skill-Kette für Referenzprojekte. Er fragt, was entstehen soll, ruft die passenden Skills in der richtigen Reihenfolge auf und sorgt dafür, dass jedes Derivat geprüft wird. Er schreibt selbst keine Texte.

Version 0.1.0 · Stand 07.12.2026

## Dateien

| Datei | Wofür |
|---|---|
| `references/optionen.md` | welche Derivate es gibt, ihr Status (verfügbar/folgt), die Personas |

Lies `references/optionen.md`, bevor du die Auswahl fragst.

## Kette

```
Projekttext → projektbericht-varianten → gewählte Derivate → derivate-pruefung → Freigabe durch einen Menschen
```

## Ablauf

### 1. Eingabe erkennen

| Eingabe | Vorgehen |
|---|---|
| Ein Projekttext (Beschreibung eines Beleuchtungsprojekts) | weiter mit Schritt 2, danach Schritt 3 |
| Eine Ausgabe von `projektbericht-varianten` (enthält `# Faktenblatt`) | weiter mit Schritt 2; Schritt 3 entfällt, kein neues Faktenblatt |
| Nur ein Link, nur ein Projektname oder nichts | Bitte um den Projekttext als eingefügten Text und halte an: „Bitte füge den Text des Referenzprojekts ein. Einen Link kann ich nicht als Quelle verwenden.“ Öffne keinen Link, nimm keine Fakten aus allgemeinem Wissen. |

### 2. Auswahl fragen (einmal)

Frage in einer Nachricht nach:
- **Derivate:** nur die mit Status „verfügbar“ aus `references/optionen.md`. Darunter ein Satz, welche Derivate folgen.
- **Personas:** Architekt, Elektroplaner, Lichtplanerin. Ohne Angabe gelten alle drei.

Bietet die Umgebung eine Auswahl zum Anklicken, nutze sie. Sonst frage als kurze Liste.

Frage nicht, wenn die Nachricht des Nutzers die Auswahl schon beantwortet. Nennt sie Derivate, aber keine Personas, gelten alle drei, ohne Nachfrage.

Wünscht der Nutzer ein Derivat mit Status „folgt“: Sage, dass es noch nicht verfügbar ist, und biete die verfügbaren an. Erzeuge es nicht ersatzweise selbst.

### 3. Faktenblatt und Persona-Texte

Nur bei einem Projekttext: Führe den Skill `projektbericht-varianten` aus. Sein Ergebnis ist die Grundlage für alles Weitere.

### 4. Derivate erzeugen

Führe je gewähltes Derivat dessen Skill aus (siehe `references/optionen.md`), mit der Ausgabe aus Schritt 3 oder der mitgegebenen Ausgabe und den gewählten Personas.

### 5. Prüfen

Jedes erzeugte Derivat wird mit dem Skill `derivate-pruefung` geprüft, mit frischem Kontext:
- **Kann die Umgebung einen eigenen Agenten oder Unterauftrag mit eigenem Kontext starten:** Übergib ihm nur das Faktenblatt (Abschnitt `# Faktenblatt`) und die Derivate, mit dem Auftrag, `derivate-pruefung` auszuführen. Übernimm seinen Prüfbericht unverändert.
- **Sonst:** Prüfe nicht im selben Gespräch. Gib einen Übergabeblock aus:

  > **Prüfung in einem neuen Chat:** Öffne einen neuen Chat, starte dort `derivate-pruefung` und füge den folgenden Block vollständig ein.

  Darunter in einem Block: das Faktenblatt und alle Derivate, unverändert.

### 6. Abschluss

Kurz und in dieser Reihenfolge:
1. was erzeugt wurde (Derivate je Persona)
2. das Prüfergebnis je Derivat („freigabefähig“ oder „überarbeiten“ mit den Punkten), oder der Hinweis auf den Übergabeblock
3. der Satz: „Vor der Veröffentlichung gibt ein Mensch jedes Derivat frei.“

## Grundregeln

1. Der Skill schreibt keine Derivate selbst. Die Texte kommen aus den Skills der Derivate.
2. Kein Derivat geht ohne Prüfung oder ohne Übergabeblock für die Prüfung in den Abschluss.
3. Fakten nur aus dem eingefügten Projekttext. Links werden nicht geöffnet.
4. Sprache: Deutsch.
