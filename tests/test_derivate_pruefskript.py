from pathlib import Path

from derivate_pruefskript import grenzen, posts, zeichen, hashtag_liste, fremde_zahlen

GRENZEN = Path(__file__).resolve().parent.parent / "skill/social-posts/references/grenzen.md"

BEISPIEL = """# Social-Post Architekt
## Hook
Licht, das dem Raum folgt.
## Text
Die Kirche zeigt 2700 K warmes Licht.
## Hashtags
#Lichtplanung #Architektur #Sakralbau
## Bildvorschlag
entfällt
"""


def test_grenzen_aus_datei():
    assert grenzen(GRENZEN) == {"post_min": 600, "post_max": 1300, "hook_max": 200,
                                "hashtags_min": 3, "hashtags_max": 5}


def test_posts_liest_persona_und_teile():
    p = posts(BEISPIEL)
    assert list(p) == ["Architekt"]
    assert p["Architekt"]["hook"] == "Licht, das dem Raum folgt."
    assert p["Architekt"]["bild"] == "entfällt"


def test_zeichen_ohne_markdown():
    assert zeichen("**ab** c") == 4


def test_hashtags_gezaehlt():
    assert hashtag_liste("#a #b  #c") == ["#a", "#b", "#c"]


def test_fremde_zahl_gefunden():
    assert fremde_zahlen("2700 K und 3000 K", "Lichtfarbe | 2700 K") == ["3000"]


def test_dezimalkomma_gleich_punkt():
    assert fremde_zahlen("0,5 W", "Leistung | 0.5 W") == []


def test_zahl_im_hashtag_wird_geprueft():
    assert fremde_zahlen("#Projekt2026", "Fertigstellung | 2025") == ["2026"]
