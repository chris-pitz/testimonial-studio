"""Hilfsskript für die Testprotokolle des Skills „Projektbericht-Varianten“.

Aufruf:
    python3 tests/pruefskript.py <eingabe.md> <ausgabe.md>

Was es tut:
1. Wortzahl je Webtext (ab 2.0) bzw. je Variante (bis 1.2). Titel und
   Überschriften zählen nicht mit. Beim Elektroplaner zählen die Projektdaten
   (2.0) bzw. der Kennwerte-Block (1.2) nicht mit.
2. Zahlenabgleich: listet jede Zahl, die nicht im Projekttext steht. In den
   Varianten von 1.2 sind zusätzlich Zahlen aus der Referenztabelle erlaubt,
   in den Webtexten von 2.0 nicht (Referenzwerte stehen nur im Prüfteil).

Das Skript ersetzt keine Durchsicht. Jeder Treffer wird von Hand gelesen,
z. B. sind Checklisten-Nummern oder Wortzahlen im Prüfprotokoll keine Fehler.
"""
import pathlib
import re
import sys

HIER = pathlib.Path(__file__).resolve().parent
REFERENZ = HIER.parent / "skill" / "projektbericht-varianten" / "references" / "prueffragen.md"

ZAHL = re.compile(r"\d+(?:[.,]\d+)?")


def abschnitte(text):
    """Teilt die Ausgabe an den Überschriften erster Ebene."""
    teile = {}
    aktuell = None
    for zeile in text.splitlines():
        if zeile.startswith("# "):
            aktuell = zeile[2:].strip()
            teile[aktuell] = []
        elif aktuell:
            teile[aktuell].append(zeile)
    return teile


def ohne_protokoll(zeilen):
    """Schneidet das Prüfprotokoll unter einer Variante ab."""
    ergebnis = []
    for zeile in zeilen:
        if zeile.startswith("## Prüfprotokoll"):
            break
        ergebnis.append(zeile)
    return ergebnis


FETT_UEBERSCHRIFT = re.compile(r"^\*\*[^*]+\*\*:?$")


BLOCKWOERTER = ("projektdaten", "kennwerte")


def woerter(zeilen, ohne_kennwerte=False):
    """Zählt Wörter ohne Titel und Überschriften.

    Beim Elektroplaner (ohne_kennwerte=True) zählt der Block „Projektdaten auf
    einen Blick“ (2.0) bzw. „Kennwerte“ (1.2) nicht mit. Die Zählung beginnt mit
    der ersten Überschrift nach diesem Block. Fehlt der Block oder folgt ihm
    keine Überschrift, ist die Zählung nicht möglich: Ergebnis None.
    """
    zaehlbar = []
    zaehlen = not ohne_kennwerte
    im_block = False
    for zeile in zeilen:
        roh = zeile.strip()
        ist_ueberschrift = roh.startswith("#") or FETT_UEBERSCHRIFT.match(roh)
        if ohne_kennwerte and ist_ueberschrift and not roh.startswith("## "):
            if any(w in roh.lower() for w in BLOCKWOERTER):
                im_block = True
            elif im_block:
                zaehlen = True
        if ist_ueberschrift or not zaehlen:
            continue
        zaehlbar.append(roh)
    if not zaehlen:
        return None
    text = " ".join(zaehlbar)
    text = re.sub(r"[*_>|`]", " ", text)
    return len([w for w in text.split() if re.search(r"\w", w)])


def zahlen_normal(text):
    return {z.replace(",", ".") for z in ZAHL.findall(text)}


def pruefe(eingabe, ausgabe, referenz):
    """Abschnitt -> {woerter, fremd} für Webtexte, Varianten und das Faktenblatt."""
    aus_eingabe = zahlen_normal(eingabe)
    mit_referenz = aus_eingabe | zahlen_normal(referenz)
    ergebnis = {}
    for titel, zeilen in abschnitte(ausgabe).items():
        name = titel.lower()
        if name.startswith("webtext") or name.startswith("variante"):
            text_zeilen = ohne_protokoll(zeilen)
            erlaubt = aus_eingabe if name.startswith("webtext") else mit_referenz
            ergebnis[titel] = {
                "woerter": woerter(text_zeilen, ohne_kennwerte="elektro" in name),
                "fremd": sorted(zahlen_normal("\n".join(text_zeilen)) - erlaubt),
            }
        elif titel == "Faktenblatt":
            ergebnis[titel] = {"woerter": None,
                               "fremd": sorted(zahlen_normal("\n".join(zeilen)) - mit_referenz)}
    return ergebnis


def main():
    eingabe = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    ausgabe = pathlib.Path(sys.argv[2]).read_text(encoding="utf-8")
    referenz = REFERENZ.read_text(encoding="utf-8")
    for titel, werte in pruefe(eingabe, ausgabe, referenz).items():
        print(f"== {titel}")
        if titel != "Faktenblatt":
            w = werte["woerter"]
            print(f"   Wörter: {w if w is not None else 'nicht zählbar (Block Projektdaten oder folgende Überschrift fehlt)'}")
        fremd = werte["fremd"]
        print(f"   Zahlen ohne Fundstelle: {', '.join(fremd) if fremd else 'keine'}")


if __name__ == "__main__":
    main()
