"""Hilfsskript für die Testprotokolle der Derivate (Ausbaustufe 1: Social-Posts).

Aufruf:
    python3 tests/derivate_pruefskript.py <ausgabe-projektbericht-varianten.md> <social-posts.md>

Was es tut, je Persona:
1. Zeichen von Hook + Text und vom Hook, Zahl der Hashtags, jeweils gegen
   die Grenzwerte in skill/social-posts/references/grenzen.md.
2. Zahlenabgleich: listet jede Zahl im Post, die nicht im Faktenblatt steht.

Das Faktenblatt ist der Abschnitt „# Faktenblatt“ der Ausgabe von
projektbericht-varianten. Das Skript ersetzt keine Durchsicht.
"""
import pathlib
import re
import sys

from pruefskript import abschnitte, zahlen_normal

HIER = pathlib.Path(__file__).resolve().parent
GRENZEN = HIER.parent / "skill" / "social-posts" / "references" / "grenzen.md"

TEILE = {"hook": "Hook", "text": "Text", "hashtags": "Hashtags", "bild": "Bildvorschlag"}
TABELLENZEILE = re.compile(r"^\|\s*([a-z_]+)\s*\|\s*(\d+)\s*\|\s*$")


def grenzen(pfad):
    """Liest die Tabelle „Schlüssel | Wert“ aus grenzen.md."""
    werte = {}
    for zeile in pathlib.Path(pfad).read_text(encoding="utf-8").splitlines():
        treffer = TABELLENZEILE.match(zeile.strip())
        if treffer:
            werte[treffer.group(1)] = int(treffer.group(2))
    return werte


def posts(text):
    """Persona -> {hook, text, hashtags, bild} aus der Ausgabe von social-posts."""
    ergebnis = {}
    for titel, zeilen in abschnitte(text).items():
        if not titel.startswith("Social-Post "):
            continue
        persona = titel[len("Social-Post "):].strip()
        teile = {schluessel: [] for schluessel in TEILE}
        aktuell = None
        for zeile in zeilen:
            if zeile.startswith("## "):
                name = zeile[3:].strip()
                aktuell = next((k for k, v in TEILE.items() if v == name), None)
            elif aktuell:
                teile[aktuell].append(zeile)
        ergebnis[persona] = {k: "\n".join(v).strip() for k, v in teile.items()}
    return ergebnis


def zeichen(s):
    return len(re.sub(r"[*_>]", "", s).strip())


def hashtag_liste(s):
    return re.findall(r"#\S+", s)


def fremde_zahlen(derivat, faktenblatt):
    return sorted(zahlen_normal(derivat) - zahlen_normal(faktenblatt))


def _bewertung(wert, minimum, maximum):
    return "ok" if minimum <= wert <= maximum else "außerhalb"


def main():
    ausgabe = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    beitraege = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
    faktenblatt = "\n".join(abschnitte(ausgabe).get("Faktenblatt", []))
    if not faktenblatt.strip():
        sys.exit("Kein Abschnitt „# Faktenblatt“ in der ersten Datei gefunden.")
    g = grenzen(GRENZEN)

    for persona, teil in posts(beitraege).items():
        post = f"{teil['hook']}\n{teil['text']}"
        n_post, n_hook = zeichen(post), zeichen(teil["hook"])
        n_tags = len(hashtag_liste(teil["hashtags"]))
        fremd = fremde_zahlen("\n".join(teil.values()), faktenblatt)
        print(f"== Social-Post {persona}")
        print(f"   Zeichen Post: {n_post} ({_bewertung(n_post, g['post_min'], g['post_max'])})")
        print(f"   Zeichen Hook: {n_hook} ({_bewertung(n_hook, 0, g['hook_max'])})")
        print(f"   Hashtags: {n_tags} ({_bewertung(n_tags, g['hashtags_min'], g['hashtags_max'])})")
        print(f"   Zahlen ohne Fundstelle: {', '.join(fremd) if fremd else 'keine'}")


if __name__ == "__main__":
    main()
