from pruefskript import pruefe

EINGABE = "Die Leuchten haben 3000 K und 19 W. Gebaut 1960."
REFERENZ = "| R-W1 | Büro | Ēm ≥ 500 lx |"

AUSGABE_20 = """# Webtext Architekt

## Ein Titel mit 2026

Licht mit 3000 K. Drei vier fünf.

# Webtext Elektroplaner

## Titel

**Projektdaten auf einen Blick**

- Leistung: 19 W je Leuchte
- Lichtfarbe: 3000 K

**Umsetzung und Montage**

Montage in 1960 gebauten Räumen.

# Webtext Lichtplanerin

## Titel

Referenz 500 lx im Webtext.

---

**Ab hier interner Prüfteil – nicht veröffentlichen.**

# Faktenblatt

| Leistung | 19 W |

# Prüfteil Elektroplaner

## Einordnung

Referenz: 500 lx (Referenzwert ungeprüft).
"""


def test_webtexte_werden_erkannt():
    assert list(pruefe(EINGABE, AUSGABE_20, REFERENZ)) == [
        "Webtext Architekt", "Webtext Elektroplaner", "Webtext Lichtplanerin", "Faktenblatt"]


def test_titel_zaehlt_nicht():
    assert pruefe(EINGABE, AUSGABE_20, REFERENZ)["Webtext Architekt"]["woerter"] == 7


def test_elektro_projektdaten_zaehlen_nicht():
    assert pruefe(EINGABE, AUSGABE_20, REFERENZ)["Webtext Elektroplaner"]["woerter"] == 5


def test_titelzahl_wird_geprueft():
    assert pruefe(EINGABE, AUSGABE_20, REFERENZ)["Webtext Architekt"]["fremd"] == ["2026"]


def test_referenzwert_im_webtext_ist_fremd():
    assert pruefe(EINGABE, AUSGABE_20, REFERENZ)["Webtext Lichtplanerin"]["fremd"] == ["500"]


def test_alte_variante_mit_referenz_erlaubt():
    alt = "# Variante Elektroplaner\n\n**Kennwerte**\n\n- 19 W\n\n**Einordnung**\n\nReferenz 500 lx.\n"
    ergebnis = pruefe(EINGABE, alt, REFERENZ)["Variante Elektroplaner"]
    assert ergebnis["fremd"] == []
    assert ergebnis["woerter"] == 3


ELEKTRO_TITEL_UMSETZUNG = """# Webtext Elektroplaner

## Umsetzung ohne Kompromisse

**Projektdaten auf einen Blick**

- Leistung: 19 W je Leuchte

**Montage**

Drei Wörter hier.
"""

ELEKTRO_OHNE_ABSCHNITT = """# Webtext Elektroplaner

## Titel

Nur Fließtext ohne Projektdaten.
"""


def test_elektro_titel_mit_umsetzung_zaehlt_projektdaten_nicht():
    assert pruefe(EINGABE, ELEKTRO_TITEL_UMSETZUNG, REFERENZ)["Webtext Elektroplaner"]["woerter"] == 3


def test_elektro_ohne_projektdaten_meldet_none():
    assert pruefe(EINGABE, ELEKTRO_OHNE_ABSCHNITT, REFERENZ)["Webtext Elektroplaner"]["woerter"] is None
