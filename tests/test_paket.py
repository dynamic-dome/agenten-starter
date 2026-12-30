import json
import re
import unittest
from pathlib import Path

WURZEL = Path(__file__).parents[1]
PLUGIN = WURZEL / "plugins/agenten-starter"
SKILLS = sorted(PLUGIN.glob("skills/*/SKILL.md"))


class Paket(unittest.TestCase):
    def test_skills_haben_namen_und_beschreibung(self):
        self.assertEqual(len(SKILLS), 7)
        for datei in SKILLS:
            with self.subTest(datei.parent.name):
                text = datei.read_text(encoding="utf-8")
                self.assertIn(f"\nname: {datei.parent.name}\n", text)
                beschreibung = re.search(r"\ndescription: (.{40,})\n", text)
                self.assertIsNotNone(beschreibung)
                # Ein Doppelpunkt mit Leerzeichen macht den YAML-Kopf ungültig.
                self.assertNotIn(": ", beschreibung.group(1))

    def test_jeder_skill_steht_in_der_anleitung(self):
        anleitung = (WURZEL / "HOW-TO-USE.md").read_text(encoding="utf-8")
        for datei in SKILLS:
            self.assertIn(f"| `{datei.parent.name}` |", anleitung)

    def test_sperre_blockiert_bei_ausfall(self):
        pfad = PLUGIN / "skills/einrichten/vorlagen/settings.json"
        vorlage = json.loads(pfad.read_text(encoding="utf-8"))
        hook = vorlage["hooks"]["PreToolUse"][0]["hooks"][0]
        self.assertEqual(hook["onFailure"], "block")

    def test_lokale_links_zeigen_auf_dateien(self):
        for datei in WURZEL.rglob("*.md"):
            for ziel in re.findall(r"\]\((?!https?://|#)([^)#]+)", datei.read_text(encoding="utf-8")):
                with self.subTest(f"{datei.name}: {ziel}"):
                    self.assertTrue((datei.parent / ziel).exists())


if __name__ == "__main__":
    unittest.main()
