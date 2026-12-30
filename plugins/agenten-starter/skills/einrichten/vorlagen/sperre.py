"""Befehlssperre für Claude Code (PreToolUse-Hook für Bash und PowerShell).

Schützt vor Versehen, nicht vor Absicht: Geprüft wird der Text des Befehls.
Was ein aufgerufenes Skript tut, sieht die Sperre nicht. Im Zweifel stoppt sie
zu viel, etwa wenn ein gesperrter Befehl nur in einer Commit-Nachricht steht.

Exit 0: Befehl darf weiter. Exit 2: Befehl gesperrt, Grund auf stderr.
"""
import json
import re
import sys

GIT = r"\bgit\b[^;&|\n]*?\s"
REST = r"[^;&|\n]*"
ALLES = r"\s[\"']?\.[/\\]?[\"']?(?=\s|$|[;&|)])"  # ".", "./", ".\\", auch in Anführungszeichen
VORSCHAU = r"(?!" + REST + r"\s(?:-[a-z]*n|--dry-run\b))"
# restore --staged ohne --worktree nimmt nur die Vormerkung zurück
NUR_INDEX = (r"(?!(?=" + REST + r"\s(?:--staged\b|(?-i:-S\b)))"
             r"(?!" + REST + r"\s(?:--worktree\b|(?-i:-W\b))))")

REGELN = [
    (r"(?<![\w-])(?<!git )rm\s+(?:[^\s;&|]+\s+)*?-(?:[a-z]*r[a-z]*\b|-recursive\b)",
     "Rekursives Löschen"),
    (r"\bfind\b" + REST + r"\s-delete\b", "Löschen über find"),
    (r"(?:\bremove-item|(?:^|[;&|({])\s*(?:ri|rmdir|rd|del|erase))\b" + REST + r"\s(?:-r(?:ec\w*)?|/s)\b",
     "Rekursives Löschen"),
    (GIT + r"reset\b" + REST + r"--hard\b", "Verwirft nicht gesicherte Arbeit"),
    (GIT + r"clean\b" + VORSCHAU + REST + r"\s(?:-[a-z]*f|--force\b)", "Löscht unversionierte Dateien"),
    (GIT + r"checkout\b" + REST + ALLES, "Verwirft nicht gesicherte Arbeit"),
    (GIT + r"checkout\b" + REST + r"\s(?:-f|--force)\b", "Verwirft nicht gesicherte Arbeit"),
    (GIT + r"branch\b" + REST + r"\s(?-i:-D)\b", "Löscht einen Branch ungeprüft"),
    (GIT + r"restore\b" + NUR_INDEX + REST + ALLES, "Verwirft nicht gesicherte Arbeit"),
    (GIT + r"push\b" + REST + r"\s(?:-[a-z]*f[a-z]*\b|--force|--mirror\b|\+\S)",
     "Überschreibt gemeinsame Historie"),
    (GIT + r"stash\s+(?:drop|clear)\b", "Löscht gesicherte Arbeit"),
    (r"\b(?:drop\s+(?:table|database|schema)|truncate\s+table)\b|[\"';]\s*truncate\s+\w", "Löscht Datenbankinhalte"),
    (r"(?<![\w.])\.env(?!\w)(?!\.(?:example|sample|template)\b)", "Zugriff auf Zugangsdaten"),
]


def grund(befehl):
    """Grund der Sperre oder None."""
    for muster, text in REGELN:
        if re.search(muster, befehl, re.IGNORECASE):
            return text
    return None


def main():
    try:
        eingabe = json.loads(sys.stdin.buffer.read().decode("utf-8-sig"))
        befehl = eingabe["tool_input"]["command"]
        if not isinstance(befehl, str):
            raise TypeError("command ist kein Text")
    except (ValueError, KeyError, TypeError) as fehler:
        meldung = f"Sperre: Eingabe nicht lesbar ({type(fehler).__name__}), Befehl vorsorglich gestoppt."
    else:
        treffer = grund(befehl)
        if treffer is None:
            return 0
        meldung = (f"Sperre: {treffer}. Nicht auf anderem Weg versuchen. "
                   "Dem Menschen Befehl und Wirkung nennen und ihn entscheiden lassen.")
    sys.stderr.buffer.write((meldung + "\n").encode("utf-8"))
    return 2


if __name__ == "__main__":
    sys.exit(main())
