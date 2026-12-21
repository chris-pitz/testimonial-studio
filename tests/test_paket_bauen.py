import json
import sys
import zipfile
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "werkzeuge"))

from paket_bauen import grenzen_gleich, nummerieren, plugin_bauen, skill_zip  # noqa: E402

NAMEN = ["projektbericht-varianten", "referenz-paket", "social-posts", "derivate-pruefung"]
PLUGIN_NAMEN = {
    "referenz-paket": "1-referenz-paket",
    "projektbericht-varianten": "2-projektbericht-varianten",
    "social-posts": "3-social-posts",
    "derivate-pruefung": "4-derivate-pruefung",
}


def _skill(wurzel, name):
    """Kleiner Skill-Ordner als Fixture, damit der Test nicht vom Repo-Stand abhängt."""
    ordner = wurzel / name
    (ordner / "references").mkdir(parents=True)
    (ordner / "SKILL.md").write_text(f"---\nname: {name}\ndescription: Test\n---\n", encoding="utf-8")
    (ordner / "references" / "a.md").write_text("x", encoding="utf-8")
    return ordner


@pytest.fixture
def skills(tmp_path):
    return [_skill(tmp_path / "skill", n) for n in NAMEN]


def test_skill_zip_hat_skill_md_oben(tmp_path):
    z = skill_zip(REPO / "skill" / "social-posts", tmp_path)
    namen = zipfile.ZipFile(z).namelist()
    assert "SKILL.md" in namen
    assert "references/grenzen.md" in namen
    assert z.name == "social-posts.zip"


def test_skill_zip_behaelt_namen_ohne_nummer(tmp_path):
    z = skill_zip(REPO / "skill" / "referenz-paket", tmp_path)
    text = zipfile.ZipFile(z).read("SKILL.md").decode("utf-8")
    assert "name: referenz-paket\n" in text
    assert "1-referenz-paket" not in text


def test_plugin_enthaelt_alle_skills_und_agent(skills, tmp_path):
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist")
    namen = zipfile.ZipFile(z).namelist()
    for s in PLUGIN_NAMEN.values():
        assert f"testimonial-studio/skills/{s}/SKILL.md" in namen
    assert "testimonial-studio/.claude-plugin/plugin.json" in namen
    assert "testimonial-studio/agents/derivate-pruefer.md" in namen
    assert z.name == "testimonial-studio-plugin.zip"


def test_plugin_json_name_und_version(skills, tmp_path):
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist")
    manifest = json.loads(zipfile.ZipFile(z).read("testimonial-studio/.claude-plugin/plugin.json"))
    assert manifest["name"] == "testimonial-studio"
    assert manifest["version"] == "0.2.2"
    assert "/testimonial-studio:1-referenz-paket" in manifest["description"]


def test_name_im_frontmatter_gleich_ordnername(skills, tmp_path):
    z = zipfile.ZipFile(plugin_bauen(skills, REPO / "plugin", tmp_path / "dist"))
    for neu in PLUGIN_NAMEN.values():
        text = z.read(f"testimonial-studio/skills/{neu}/SKILL.md").decode("utf-8")
        assert f"name: {neu}\n" in text


def test_nummerieren_nur_ganze_namen():
    assert nummerieren("Skill `social-posts` prüft") == "Skill `3-social-posts` prüft"
    assert nummerieren("derivate-pruefer bleibt") == "derivate-pruefer bleibt"
    assert nummerieren("Social-Posts und # Social-Post Architekt") == "Social-Posts und # Social-Post Architekt"
    assert nummerieren("`derivate-pruefung/references/pruefpunkte.md`") == "`4-derivate-pruefung/references/pruefpunkte.md`"
    assert nummerieren("referenz-paket-neu") == "referenz-paket-neu"


def test_nummerieren_ist_nicht_doppelt(skills, tmp_path):
    t = nummerieren("a referenz-paket b")
    assert nummerieren(t) == t


def test_querverweise_im_plugin_nummeriert(tmp_path):
    ordner = _skill(tmp_path / "skill", "social-posts")
    (ordner / "references" / "b.md").write_text("Kopie in `derivate-pruefung/references/pruefpunkte.md`", encoding="utf-8")
    z = zipfile.ZipFile(plugin_bauen([ordner], REPO / "plugin", tmp_path / "dist"))
    text = z.read("testimonial-studio/skills/3-social-posts/references/b.md").decode("utf-8")
    assert "`4-derivate-pruefung/references/pruefpunkte.md`" in text


def test_agent_verweist_auf_nummerierten_skill(skills, tmp_path):
    z = zipfile.ZipFile(plugin_bauen(skills, REPO / "plugin", tmp_path / "dist"))
    text = z.read("testimonial-studio/agents/derivate-pruefer.md").decode("utf-8")
    assert "name: derivate-pruefer\n" in text
    assert "`4-derivate-pruefung`" in text
    assert "Skill 1-referenz-paket" in text


def test_kein_soll_im_paket(skills, tmp_path):
    (skills[0] / "tests").mkdir()
    (skills[0] / "tests" / "01-soll.md").write_text("x", encoding="utf-8")
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist")
    namen = zipfile.ZipFile(z).namelist()
    assert not any("soll" in n.lower() or "/tests/" in n for n in namen)


def test_grenzen_kopie_gleich():
    assert grenzen_gleich(REPO / "skill/social-posts/references/grenzen.md",
                          REPO / "skill/derivate-pruefung/references/pruefpunkte.md")


def test_grenzen_abweichung_erkannt(tmp_path):
    a = tmp_path / "a.md"
    b = tmp_path / "b.md"
    a.write_text("| post_min | 600 |\n| post_max | 1300 |\n", encoding="utf-8")
    b.write_text("| post_min | 600 |\n| post_max | 1200 |\n", encoding="utf-8")
    assert not grenzen_gleich(a, b)


def test_sollwerte_datei_bleibt_im_paket(skills, tmp_path):
    (skills[1] / "references" / "sollwerte-normen.md").write_text("x", encoding="utf-8")
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist")
    assert "testimonial-studio/skills/1-referenz-paket/references/sollwerte-normen.md" in zipfile.ZipFile(z).namelist()


def test_nur_positivliste_im_paket(skills, tmp_path):
    (skills[1] / "README.md").write_text("x", encoding="utf-8")
    (skills[1] / "evals").mkdir()
    (skills[1] / "evals" / "a.md").write_text("x", encoding="utf-8")
    z = skill_zip(skills[1], tmp_path)
    assert sorted(zipfile.ZipFile(z).namelist()) == ["SKILL.md", "references/a.md"]


def test_grenzen_leere_tabellen_nicht_gleich(tmp_path):
    a = tmp_path / "a.md"
    a.write_text("keine Tabelle", encoding="utf-8")
    assert not grenzen_gleich(a, a)


def _beispiele(tmp_path):
    ordner = tmp_path / "eingaben"
    (ordner / "derivate").mkdir(parents=True)
    (ordner / "01-a-eingabe.md").write_text("# Text A\n", encoding="utf-8")
    (ordner / "02-b-eingabe.md").write_text("# Text B\n", encoding="utf-8")
    (ordner / "02-b-varianten.md").write_text("Ausgabe", encoding="utf-8")
    (ordner / "derivate" / "02-b-varianten.md").write_text("Ausgabe", encoding="utf-8")
    anleitung = tmp_path / "so-testest-du.md"
    anleitung.write_text("# So testest du\n", encoding="utf-8")
    return ordner, anleitung


def test_plugin_enthaelt_beispieleingaben_und_anleitung(skills, tmp_path):
    ordner, anleitung = _beispiele(tmp_path)
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist", ordner, anleitung)
    namen = zipfile.ZipFile(z).namelist()
    assert "testimonial-studio/beispieleingaben/01-a-eingabe.md" in namen
    assert "testimonial-studio/beispieleingaben/02-b-eingabe.md" in namen
    assert "testimonial-studio/beispieleingaben/SO-TESTEST-DU.md" in namen


def test_nur_eingaben_keine_ableitungen_in_beispieleingaben(skills, tmp_path):
    ordner, anleitung = _beispiele(tmp_path)
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist", ordner, anleitung)
    namen = [n for n in zipfile.ZipFile(z).namelist() if "/beispieleingaben/" in n]
    assert sorted(n.rsplit("/", 1)[1] for n in namen) == [
        "01-a-eingabe.md", "02-b-eingabe.md", "SO-TESTEST-DU.md"]


def test_ohne_beispiele_kein_ordner(skills, tmp_path):
    z = plugin_bauen(skills, REPO / "plugin", tmp_path / "dist")
    assert not any("beispieleingaben" in n for n in zipfile.ZipFile(z).namelist())


def test_repo_anleitung_und_eingaben_vorhanden():
    assert (REPO / "plugin" / "so-testest-du.md").is_file()
    assert len(list((REPO / "tests" / "eingaben").glob("*-eingabe.md"))) == 5


def test_anleitung_nennt_nur_nummerierte_skills():
    text = (REPO / "plugin" / "so-testest-du.md").read_text(encoding="utf-8")
    assert nummerieren(text) == text
    assert "/testimonial-studio:1-referenz-paket" in text
