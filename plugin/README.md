# Plugin `testimonial-studio`

Quelle des Claude-Plugins. Das fertige Plugin baut `werkzeuge/paket_bauen.py` nach `dist/testimonial-studio-plugin.zip`.

Bis Version 0.1.0 hieß das Plugin `referenz-kette`. Seit 0.2.0 heißt es `testimonial-studio`, und die Skills tragen im Plugin eine Nummer vor dem Namen, damit die Reihenfolge im Menü sichtbar ist.

## Aufbau im fertigen Plugin

```
testimonial-studio/
├── .claude-plugin/
│   └── plugin.json                  ← aus plugin/plugin.json
├── agents/
│   └── derivate-pruefer.md          ← Prüf-Agent mit frischem Kontext
├── beispieleingaben/                ← seit 0.2.1: fünf Beispieltexte und SO-TESTEST-DU.md
└── skills/
    ├── 1-referenz-paket/            ← Start, aufrufbar als /testimonial-studio:1-referenz-paket
    ├── 2-projektbericht-varianten/
    ├── 3-social-posts/
    └── 4-derivate-pruefung/
```

## Reihenfolge für Nutzer

Nur Schritt 1 wird gestartet. Die Schritte 2 bis 4 laufen daraus. Sie lassen sich auch einzeln aufrufen, zum Beispiel Schritt 4 in einem neuen Chat, wenn dort ein Text geprüft werden soll.

| Schritt | Skill im Plugin | Zweck |
|---|---|---|
| 1 | `1-referenz-paket` | Start: Auswahl der Derivate und Personas |
| 2 | `2-projektbericht-varianten` | Faktenblatt und drei Persona-Texte |
| 3 | `3-social-posts` | LinkedIn-Post je Persona |
| 4 | `4-derivate-pruefung` | Prüfung gegen das Faktenblatt (Agent `derivate-pruefer`) |

## Der Prüf-Agent `derivate-pruefer`

Er ist die getrennte Prüfinstanz der Kette. `1-referenz-paket` ruft ihn nach den Posts auf. Er kennt die Entstehung der Texte nicht und bekommt nur das Faktenblatt und die Derivate. Er lädt `4-derivate-pruefung`, bewertet mit sieben festen Punkten und gibt nur die Prüfberichte mit dem Schlusssatz zurück. Er überarbeitet nichts, bewertet nicht ohne Faktenblatt und hat nur Lesewerkzeuge und das Laden von Skills. Grund: Eine Prüfung im selben Gespräch findet die eigenen Fehler nicht, ein frischer Kontext findet sie.

Kann die Umgebung keinen Agenten starten, gibt `1-referenz-paket` stattdessen einen Übergabeblock für einen neuen Chat aus. Beide Wege sind richtig und getestet: Im installierten Plugin lief die Prüfung über den Agenten, in Simulationen ohne Agenten über den Übergabeblock.

## Beispieleingaben und Anleitung (seit 0.2.1)

`werkzeuge/paket_bauen.py` legt in das Plugin den Ordner `beispieleingaben/`: die fünf Beispieltexte `tests/eingaben/*-eingabe.md` und die Anleitung `plugin/so-testest-du.md` (im Plugin als `SO-TESTEST-DU.md`) mit fünf Startfällen. Kein Skill verweist darauf. Soll-Dateien, Startfall-Dateien und Ableitungen gelangen nicht hinein. Der Bau bricht ab, wenn die Eingaben oder die Anleitung fehlen.

## Nummern setzt das Bauskript

Im Repo bleiben die Ordner `skill/referenz-paket`, `skill/projektbericht-varianten`, `skill/social-posts` und `skill/derivate-pruefung` mit ihren Namen. `werkzeuge/paket_bauen.py` setzt beim Bau des Plugins die Nummer vor jeden Skill-Namen: den Ordner, `name:` im Frontmatter und jeden Verweis in den Texten, im Agenten und in `plugin.json`. Die einzelnen Skill-ZIPs in `dist/` behalten ihre Namen ohne Nummer. Die Zuordnung steht in `PLUGIN_NUMMERN` im Skript. Ein neuer Skill bekommt dort eine Nummer.

## Format geprüft am 07.12.2026

Nach der Plugin-Referenz von Claude Code (code.claude.com/docs/en/plugins-reference):
- Nur `plugin.json` liegt in `.claude-plugin/`. Alle anderen Ordner liegen auf oberster Ebene des Plugins.
- Skills liegen als Ordner mit `SKILL.md` unter `skills/`. Agenten sind Markdown-Dateien mit Frontmatter unter `agents/`.
- `commands/` gilt als älteres Format; für neue Plugins werden Skills empfohlen. Deshalb hat das Plugin keinen eigenen Befehl: Der Start-Skill ist selbst der Einstieg. Skills aus Plugins laufen mit dem Plugin-Namen davor, hier `/testimonial-studio:1-referenz-paket`.
- Der Prüf-Agent hat im Frontmatter nur Lesewerkzeuge und das Laden von Skills (`tools`). Er kann nichts schreiben und nichts ausführen.

## Version

`version` in `plugin.json` wird bei jedem neuen Derivat erhöht. 0.1.0 = Ausbaustufe 1 (Social-Posts und Prüfung, Name `referenz-kette`). 0.2.0 = Umbenennung in `testimonial-studio` und nummerierte Skills. 0.2.1 = Beispieleingaben und Anleitung „So testest du“ im Plugin. 0.2.2 = `projektbericht-varianten` 2.1 mit der Tonalitätsdatei `references/tonalitaet.md` (21.12.2026); Aufbau und Aufruf unverändert.

## Nach dem Update

Das alte Plugin `referenz-kette` deinstallieren, bevor `testimonial-studio` installiert wird. Sonst sind beide Plugins nebeneinander im Menü.
