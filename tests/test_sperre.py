"""Die Beispiele werden nur als Text an die Sperre gegeben, nie ausgeführt."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

SPERRE = Path(__file__).parents[1] / "plugins/agenten-starter/skills/einrichten/vorlagen/sperre.py"

GESPERRT = [
    "rm -rf build", "rm -r build", "rm -fr build", "rm --recursive build", "rm build -R",
    "cd x && rm -rf y", "/bin/rm -rf y", 'bash -c "rm -rf y"',
    "find . -name '*.tmp' -delete",
    "Remove-Item -Recurse -Force build", "Remove-Item build -r", "rmdir /s build", "cd x; del /s y",
    "git checkout -f main", "git branch -D alt",
    "git reset --hard", "git reset --hard --gegenprobe", "git -C repo reset --hard HEAD~1",
    "git clean -fd", "git clean -d --force",
    "git checkout -- .", "git checkout .", "git restore .", "git restore --staged --worktree .",
    "git restore ./", 'git checkout -- "./"', "git restore .\\", "git restore -S -W .", "git restore -s HEAD~1 .",
    "git push --force", "git push -f origin main", "git push --force-with-lease", "git push origin +main",
    "git push --mirror origin",
    "git stash drop", "git stash clear",
    'sqlite3 a.db "DROP TABLE kunden"', "psql -c 'truncate table x'", 'psql -c "TRUNCATE kunden"',
    "cat .env", "cat config/.env", "grep KEY .env.production", "source ./.env",
]
ERLAUBT = [
    "git status", "ls -r", "rm datei.txt", "rm -f datei.txt", "rm a; ls -r", "git rm -r --cached x",
    "docker run --rm -it bild", "find . -name '*.py'", "Remove-Item datei.txt", "Get-ChildItem -Recurse",
    "git reset HEAD datei", "git clean -n", "git clean -nfd", "git clean -fd --dry-run", "git checkout main", "git checkout -b neu", "git restore datei.py",
    "git restore ./src/a.py", "git restore --staged .", "git restore -S .", "git push origin main", "git push -u origin feature-f", "git stash", "git stash pop",
    "sqlite3 a.db 'select * from kunden'",
    "cat .env.example", "node -e 'console.log(process.env.HOME)'", "cat .envrc", "echo formular", 'grep "del" -r src', "git branch -d alt", "truncate -s 0 log.txt",
    "python -m unittest", "grep -r model src", "git log --format=%h",
]


def lauf(roh):
    return subprocess.run([sys.executable, str(SPERRE)], input=roh, capture_output=True, timeout=20)


def befehl(text):
    return lauf(json.dumps({"tool_input": {"command": text}}).encode("utf-8"))


class Sperre(unittest.TestCase):
    def test_gesperrt(self):
        for text in GESPERRT:
            with self.subTest(text):
                ergebnis = befehl(text)
                self.assertEqual(ergebnis.returncode, 2)
                self.assertIn("Sperre:", ergebnis.stderr.decode("utf-8"))

    def test_erlaubt(self):
        for text in ERLAUBT:
            with self.subTest(text):
                self.assertEqual(befehl(text).returncode, 0)

    def test_unlesbare_eingabe_wird_gestoppt(self):
        for roh in (b"", b"kein json", b"[]", b"{}", b'{"tool_input": {"command": 5}}', b"\xff\xfe"):
            with self.subTest(roh):
                self.assertEqual(lauf(roh).returncode, 2)


if __name__ == "__main__":
    unittest.main()
