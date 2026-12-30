import json
import os
import re
import subprocess
import sys
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

SKILLS = Path(__file__).parents[1] / "plugins/agenten-starter/skills"
FRAGE = SKILLS / "helfer-beauftragen/scripts/frage_modell.py"
SCHWELLE = SKILLS / "regelkreis/scripts/schwelle.py"


def antwort(text="Grüße", ende="stop"):
    return 200, {"model": "m", "choices": [{"message": {"content": text}, "finish_reason": ende}],
                 "usage": {"prompt_tokens": 3, "completion_tokens": 2}}


class Attrappe(BaseHTTPRequestHandler):
    plan = antwort()
    gesehen = []

    def do_POST(self):
        inhalt = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.gesehen.append((self.path, self.headers.get("Authorization"), inhalt))
        code, daten = self.plan
        self.send_response(code)
        if code == 302:
            self.send_header("Location", "/anderswo")
        self.end_headers()
        self.wfile.write(daten if isinstance(daten, bytes) else json.dumps(daten).encode())

    def do_GET(self):
        self.gesehen.append((self.path, self.headers.get("Authorization"), None))
        self.send_response(200)
        self.end_headers()

    def log_message(self, *args):
        pass


class FrageModell(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Attrappe)
        threading.Thread(target=self.server.serve_forever, daemon=True).start()
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        Attrappe.gesehen = []
        self.url = f"http://127.0.0.1:{self.server.server_port}/v1"

    def frage(self, plan=None, eingabe="Fasse zusammen: Übung", **umgebung):
        Attrappe.plan = plan or antwort()
        env = {k: v for k, v in os.environ.items() if not k.startswith("HELFER_") and "proxy" not in k.lower()}
        env.update({"HELFER_URL": self.url, "HELFER_MODELL": "m", **umgebung})
        return subprocess.run([sys.executable, str(FRAGE), "-"], input=eingabe.encode(), capture_output=True,
                              env=env, timeout=20)

    def test_antwort_kommt_mit_umlauten_an(self):
        r = self.frage(HELFER_KEY="geheim")
        self.assertEqual((r.returncode, r.stdout.decode().strip()), (0, "Grüße"))
        pfad, schluessel, inhalt = Attrappe.gesehen[0]
        self.assertEqual((pfad, schluessel), ("/v1/chat/completions", "Bearer geheim"))
        self.assertEqual(inhalt["messages"][0]["content"], "Fasse zusammen: Übung")
        self.assertNotIn(b"geheim", r.stderr)

    def test_unbrauchbare_antworten_sind_fehler(self):
        faelle = {"abgeschnitten": antwort(ende="length"), "leer": antwort(text=""), "null": antwort(text=None),
                  "gefiltert": antwort(ende="content_filter"), "werkzeug": antwort(ende="tool_calls"),
                  "ohne grund": antwort(ende=None), "liste": antwort(text=["x"]),
                  "verbrauch": (200, {**antwort()[1], "usage": "x"}),
                  "serverfehler": (500, {}), "kein json": (200, b"<html>"), "falsche form": (200, []),
                  "ohne auswahl": (200, {"choices": []})}
        for name, plan in faelle.items():
            with self.subTest(name):
                r = self.frage(plan)
                self.assertEqual(r.returncode, 1)
                self.assertEqual(r.stdout, b"")
                self.assertNotIn(b"Traceback", r.stderr)

    def test_fehlertext_des_servers_wird_nicht_gezeigt(self):
        r = self.frage((401, b"falscher Schluessel: geheim"), HELFER_KEY="geheim")
        self.assertEqual(r.returncode, 1)
        self.assertNotIn(b"geheim", r.stderr + r.stdout)

    def test_lokal_geht_nicht_ueber_den_proxy(self):
        # An Port 9 lauscht niemand: Ginge der Auftrag über den Proxy, scheiterte er.
        r = self.frage(http_proxy="http://127.0.0.1:9", no_proxy="")
        self.assertEqual(r.returncode, 0, r.stderr)

    def test_umleitung_wird_nicht_verfolgt(self):
        r = self.frage((302, {}), HELFER_KEY="geheim")
        self.assertEqual(r.returncode, 1)
        self.assertEqual(len(Attrappe.gesehen), 1)

    def test_falsche_einrichtung_sendet_nichts(self):
        for umgebung in ({"HELFER_URL": "http://llm.example.com/v1"}, {"HELFER_URL": ""}, {"HELFER_MODELL": ""},
                         {"HELFER_URL": "http://127.0.0.1.example.com/v1"}, {"HELFER_MAX_TOKENS": "viel"},
                         {"eingabe": "  "}):
            with self.subTest(umgebung):
                self.assertEqual(self.frage(**umgebung).returncode, 2)
        self.assertEqual(Attrappe.gesehen, [])


class Schwelle(unittest.TestCase):
    def lauf(self, *werte):
        return subprocess.run([sys.executable, str(SCHWELLE), *werte], capture_output=True, timeout=20)

    def test_beispiel_nennt_die_gerechneten_zahlen(self):
        zeilen = self.lauf("20", "0.15", "0.5").stdout.decode()
        beispiel = (SKILLS / "regelkreis/beispiel.md").read_text(encoding="utf-8").replace("*", "")
        belegt = re.findall(r"\| (\d) von 20 \| ([\d,]+) % \| ([\d,]+) % \|", beispiel)
        self.assertEqual(len(belegt), 4)
        for k, falsch, erkannt in belegt:
            muster = rf"{k}/20 \|\s+{falsch.replace(',', '[.]')}% \|\s+{erkannt.replace(',', '[.]')}%"
            self.assertRegex(zeilen, muster)

    def test_untrennbare_quoten_werden_gemeldet(self):
        self.assertIn("Block vergrößern", self.lauf("20", "0.15", "0.16").stdout.decode())
        self.assertNotIn("Block vergrößern", self.lauf("20", "0.15", "0.5").stdout.decode())

    def test_unsinnige_eingaben(self):
        for werte in ((), ("20", "0.5", "0.15"), ("0", "0.1", "0.5"), ("20", "15", "50"), ("x", "0.1", "0.5")):
            with self.subTest(werte):
                self.assertEqual(self.lauf(*werte).returncode, 2)


if __name__ == "__main__":
    unittest.main()
