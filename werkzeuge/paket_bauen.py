"""Baut die Pakete der Skill-Kette.

Aufruf (aus dem Repo-Wurzelordner):
    python3 werkzeuge/paket_bauen.py

Ergebnis in dist/:
- je Skill eine ZIP mit SKILL.md auf oberster Ebene (zum Hochladen als einzelner
  Skill, z. B. in Claude; als persönlicher Skill in Copilot Chat gedacht,
  der Test in Copilot steht aus). Diese Skills behalten ihre Namen ohne Nummer.
- testimonial-studio-plugin.zip: das Claude-Plugin mit allen Skills und dem Prüf-Agenten
  sowie dem Ordner beispieleingaben/ (die fünf Beispieltexte aus tests/eingaben/ und
  die Anleitung plugin/so-testest-du.md; keine Soll-Dateien, keine Startfall-Dateien).
  Im Plugin tragen die Skills eine Nummer vor dem Namen (1-referenz-paket usw.), damit
  die Reihenfolge im Menü sichtbar ist. Die Nummern setzt dieses Skript beim Bau, im
  Repo bleiben die Ordner und Texte unverändert.

Der Bau bricht ab, wenn die Grenzwerte in social-posts und die Kopie in
derivate-pruefung voneinander abweichen. In ein Paket gelangen nur SKILL.md und
die Ordner references/, scripts/ und assets/ eines Skills.
"""
import pathlib
import re
import shutil
import sys
import tempfile
import zipfile

REPO = pathlib.Path(__file__).resolve().parent.parent
SKILL_NAMEN = ["referenz-paket", "projektbericht-varianten", "social-posts", "derivate-pruefung"]
PLUGIN_NAME = "testimonial-studio"
# Name im Repo -> Name im Plugin (Reihenfolge der Kette)
PLUGIN_NUMMERN = {
    "referenz-paket": "1-referenz-paket",
    "projektbericht-varianten": "2-projektbericht-varianten",
    "social-posts": "3-social-posts",
    "derivate-pruefung": "4-derivate-pruefung",
}
TEXT_ENDUNGEN = {".md", ".json", ".txt"}
NAMEN_MUSTER = re.compile(
    r"(?<![\w-])(" + "|".join(re.escape(n) for n in PLUGIN_NUMMERN) + r")(?![\w-])"
)
TABELLENZEILE = re.compile(r"^\|\s*([a-z_]+)\s*\|\s*(\d+)\s*\|\s*$")


ERLAUBTE_ORDNER = {"references", "scripts", "assets"}
SCHLUESSEL = {"post_min", "post_max", "hook_max", "hashtags_min", "hashtags_max"}


def nummerieren(text):
    """Setzt vor jeden Skill-Namen im Text seine Nummer (nur ganze Namen, nicht doppelt)."""
    return NAMEN_MUSTER.sub(lambda m: PLUGIN_NUMMERN[m.group(1)], text)


def _kopieren(quelle, ziel):
    """Kopiert eine Datei; Textdateien mit nummerierten Skill-Namen."""
    ziel.parent.mkdir(parents=True, exist_ok=True)
    if quelle.suffix.lower() in TEXT_ENDUNGEN:
        text = quelle.read_text(encoding="utf-8")
        ziel.write_text(nummerieren(text), encoding="utf-8", newline="")
    else:
        shutil.copy(quelle, ziel)


def _erlaubt(pfad):
    """Positivliste: SKILL.md und alles unter references/, scripts/, assets/."""
    if pfad.name.startswith(".") or "__pycache__" in pfad.parts:
        return False
    return pfad.as_posix() == "SKILL.md" or (len(pfad.parts) > 1 and pfad.parts[0] in ERLAUBTE_ORDNER)


def _dateien(ordner):
    return sorted(p for p in ordner.rglob("*") if p.is_file() and _erlaubt(p.relative_to(ordner)))


def skill_zip(ordner, ziel):
    ordner, ziel = pathlib.Path(ordner), pathlib.Path(ziel)
    if not (ordner / "SKILL.md").is_file():
        raise FileNotFoundError(f"Keine SKILL.md in {ordner}")
    ziel.mkdir(parents=True, exist_ok=True)
    datei = ziel / f"{ordner.name}.zip"
    with zipfile.ZipFile(datei, "w", zipfile.ZIP_DEFLATED) as z:
        for p in _dateien(ordner):
            z.write(p, p.relative_to(ordner).as_posix())
    return datei


BEISPIEL_MUSTER = "*-eingabe.md"
ANLEITUNG_ZIEL = "SO-TESTEST-DU.md"


def plugin_bauen(skills, plugin, ziel, beispiele=None, anleitung=None):
    """Baut die Plugin-ZIP. Mit `beispiele` (Ordner) kommen dessen *-eingabe.md (nur oberste
    Ebene) in den Ordner beispieleingaben/; mit `anleitung` (Datei) die Anleitung dazu."""
    plugin, ziel = pathlib.Path(plugin), pathlib.Path(ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        wurzel = pathlib.Path(tmp) / PLUGIN_NAME
        _kopieren(plugin / "plugin.json", wurzel / ".claude-plugin" / "plugin.json")
        for agent in sorted((plugin / "agents").rglob("*")):
            if agent.is_file():
                _kopieren(agent, wurzel / "agents" / agent.relative_to(plugin / "agents"))
        for ordner in map(pathlib.Path, skills):
            if not (ordner / "SKILL.md").is_file():
                raise FileNotFoundError(f"Keine SKILL.md in {ordner}")
            name = PLUGIN_NUMMERN.get(ordner.name, ordner.name)
            for p in _dateien(ordner):
                _kopieren(p, wurzel / "skills" / name / p.relative_to(ordner))
        if beispiele is not None:
            for p in sorted(pathlib.Path(beispiele).glob(BEISPIEL_MUSTER)):
                _kopieren(p, wurzel / "beispieleingaben" / p.name)
        if anleitung is not None:
            _kopieren(pathlib.Path(anleitung), wurzel / "beispieleingaben" / ANLEITUNG_ZIEL)
        datei = ziel / f"{PLUGIN_NAME}-plugin.zip"
        with zipfile.ZipFile(datei, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(wurzel.rglob("*")):
                if p.is_file():
                    z.write(p, p.relative_to(wurzel.parent).as_posix())
    return datei


def _grenzwerte(pfad):
    werte = {}
    for zeile in pathlib.Path(pfad).read_text(encoding="utf-8").splitlines():
        treffer = TABELLENZEILE.match(zeile.strip())
        if treffer:
            werte[treffer.group(1)] = int(treffer.group(2))
    return werte


def grenzen_gleich(social, pruefung):
    """Gleich nur, wenn beide Dateien genau die erwarteten Schlüssel mit gleichen Werten haben."""
    a, b = _grenzwerte(social), _grenzwerte(pruefung)
    return set(a) == SCHLUESSEL and a == b


def main():
    skills = [REPO / "skill" / n for n in SKILL_NAMEN]
    fehlend = [s.name for s in skills if not (s / "SKILL.md").is_file()]
    if fehlend:
        sys.exit(f"Abbruch: Skill-Ordner fehlen: {', '.join(fehlend)}")
    if not grenzen_gleich(REPO / "skill/social-posts/references/grenzen.md",
                          REPO / "skill/derivate-pruefung/references/pruefpunkte.md"):
        sys.exit("Abbruch: Grenzwerte in social-posts/references/grenzen.md und "
                 "derivate-pruefung/references/pruefpunkte.md weichen ab.")
    dist = REPO / "dist"
    for s in skills:
        print(skill_zip(s, dist).relative_to(REPO))
    beispiele = REPO / "tests" / "eingaben"
    anleitung = REPO / "plugin" / "so-testest-du.md"
    if not list(beispiele.glob(BEISPIEL_MUSTER)) or not anleitung.is_file():
        sys.exit("Abbruch: Beispieleingaben (tests/eingaben/*-eingabe.md) oder "
                 "plugin/so-testest-du.md fehlen.")
    print(plugin_bauen(skills, REPO / "plugin", dist, beispiele, anleitung).relative_to(REPO))


if __name__ == "__main__":
    main()
