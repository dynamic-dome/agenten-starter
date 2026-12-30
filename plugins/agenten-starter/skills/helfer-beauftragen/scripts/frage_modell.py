"""Schickt einen Auftrag an ein Modell mit OpenAI-kompatibler Schnittstelle.

Aufruf: python frage_modell.py auftrag.txt        (oder "-" für die Standardeingabe)

Umgebungsvariablen:
  HELFER_URL         Adresse bis einschließlich /v1, z. B. http://127.0.0.1:11434/v1
  HELFER_MODELL      Modellname
  HELFER_KEY         Schlüssel, falls der Server einen verlangt
  HELFER_MAX_TOKENS  Obergrenze für die Antwort (Standard 2000)
  HELFER_SEKUNDEN    längste Wartezeit ohne Daten (Standard 120)

Antwort auf stdout, Verbrauch und Fehler auf stderr. Lokale Adressen gehen nie über einen Proxy.
Exit 0: Das Modell hat regulär zu Ende geantwortet (sagt nichts über die Richtigkeit).
Exit 1: Anfrage gescheitert oder Antwort unvollständig, dann steht nichts auf stdout.
Exit 2: falsch aufgerufen oder eingerichtet, nichts gesendet.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from urllib.parse import urlsplit

LOKAL = {"127.0.0.1", "localhost", "::1"}


class KeineUmleitung(urllib.request.HTTPRedirectHandler):
    """Eine Umleitung könnte Auftrag und Schlüssel an einen anderen Server tragen."""

    def redirect_request(self, *args, **kwargs):
        return None


def melde(text):
    print(f"frage_modell: {text}", file=sys.stderr)


def oeffner(anfrage):
    regeln = [KeineUmleitung]
    if urlsplit(anfrage.full_url).hostname in LOKAL:
        regeln.append(urllib.request.ProxyHandler({}))
    return urllib.request.build_opener(*regeln)


def lies_auftrag(argumente):
    if len(argumente) != 1:
        raise ValueError("genau eine Auftragsdatei angeben, oder - für die Standardeingabe")
    if argumente[0] == "-":
        roh = sys.stdin.buffer.read()
    else:
        with open(argumente[0], "rb") as datei:
            roh = datei.read()
    text = roh.decode("utf-8-sig").strip()
    if not text:
        raise ValueError("der Auftrag ist leer")
    return text


def baue_anfrage(text, umgebung):
    url, modell = umgebung.get("HELFER_URL", "").rstrip("/"), umgebung.get("HELFER_MODELL", "")
    if not url or not modell:
        raise ValueError("HELFER_URL und HELFER_MODELL müssen gesetzt sein")
    teile = urlsplit(url)
    if teile.scheme != "https" and not (teile.scheme == "http" and teile.hostname in LOKAL):
        raise ValueError("unverschlüsseltes http ist nur für den eigenen Rechner erlaubt")
    kopf = {"Content-Type": "application/json"}
    if umgebung.get("HELFER_KEY"):
        kopf["Authorization"] = "Bearer " + umgebung["HELFER_KEY"]
    inhalt = {
        "model": modell,
        "messages": [{"role": "user", "content": text}],
        "max_tokens": int(umgebung.get("HELFER_MAX_TOKENS", "2000")),
        "stream": False,
    }
    return urllib.request.Request(url + "/chat/completions", json.dumps(inhalt).encode("utf-8"), kopf)


def main(argumente, umgebung):
    try:
        anfrage = baue_anfrage(lies_auftrag(argumente), umgebung)
        wartezeit = float(umgebung.get("HELFER_SEKUNDEN", "120"))
    except (OSError, ValueError) as fehler:
        melde(f"nichts gesendet, {fehler}")
        return 2
    try:
        with oeffner(anfrage).open(anfrage, timeout=wartezeit) as antwort:
            daten = json.load(antwort)
        wahl = daten["choices"][0]
        text, ende = wahl["message"].get("content") or "", wahl.get("finish_reason")
        verbrauch = daten.get("usage") or {}
        if not isinstance(text, str) or not isinstance(verbrauch, dict):
            raise TypeError("unerwartete Form der Antwort")
    except urllib.error.HTTPError as fehler:
        # Den Fehlertext nicht zeigen: Er kann Auftrag oder Schlüssel wiederholen.
        melde(f"Server antwortet mit Fehler {fehler.code}, Einzelheiten stehen im Protokoll des Servers")
        return 1
    except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError) as fehler:
        melde(f"Anfrage gescheitert ({type(fehler).__name__}: {fehler})")
        return 1
    melde(f"Modell {daten.get('model', 'unbekannt')}, Token rein {verbrauch.get('prompt_tokens', '?')}, "
          f"raus {verbrauch.get('completion_tokens', '?')}")
    if ende == "length":
        melde("Antwort abgeschnitten und verworfen. HELFER_MAX_TOKENS erhöhen oder Auftrag teilen.")
        return 1
    if ende != "stop" or not text.strip():
        melde(f"Antwort leer oder nicht regulär beendet (Grund: {ende}), verworfen")
        return 1
    print(text)
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:], os.environ))
