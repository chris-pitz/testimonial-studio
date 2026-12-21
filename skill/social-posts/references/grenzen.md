# Grenzwerte für LinkedIn-Posts

> Stand 07.12.2026. Vorläufige Startwerte, freigegeben von der Skill-Verantwortung. Änderungen nur in dieser Datei. Eine Kopie der Tabelle steht in `derivate-pruefung/references/pruefpunkte.md` und wird bei jeder Änderung mitgezogen; das Bauskript bricht ab, wenn beide abweichen.

## Zahlenwerte

| Schlüssel | Wert |
|---|---|
| post_min | 600 |
| post_max | 1300 |
| hook_max | 200 |
| hashtags_min | 3 |
| hashtags_max | 5 |

Bedeutung:
- `post_min`, `post_max`: Zeichen inklusive Leerzeichen für Hook und Text zusammen, ohne Hashtags und Bildvorschlag
- `hook_max`: Zeichen inklusive Leerzeichen für den Hook (der Teil vor „mehr anzeigen“)
- `hashtags_min`, `hashtags_max`: Zahl der Hashtags

## Weitere Vorgaben

- Keine Emojis.
- Kein Link im Post.
- Bildvorschlag: ein Satz, nur wenn eine Bildliste mitgegeben wurde. Sonst steht dort „entfällt“.
