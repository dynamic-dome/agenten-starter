# So nutzt du das Paket

## Voraussetzungen
- Claude Code ab 2.1.295
- Python 3.9 oder neuer für die Befehlssperre, keine weiteren Pakete
- Freigabe durch die eigene IT, wenn es in einer Firma läuft

## Skills

| Skill | Wofür |
|---|---|
| `einrichten` | Projekt vorbereiten: Fragen, Regeldatei, Sperre, Gegenprobe |
| `ziel-klaeren` | Aus einem Wunsch einen prüfbaren Auftrag machen |
| `helfer-beauftragen` | Teilaufgaben an Subagenten oder andere Modelle geben |
| `gegenpruefen` | Fertige Arbeit gegen den Auftrag belegen |
| `fehlersuche` | Ursache finden, bevor repariert wird |
| `uebergabe` | Stand so festhalten, dass jemand anderes weitermachen kann |
| `regelkreis` | Messen, vergleichen, eingreifen |

Aufruf: `/agenten-starter:<skill>`. Claude lädt passende Skills auch von selbst.

**Tipp:** Mit `einrichten` und `gegenpruefen` anfangen, den Rest nach Bedarf.

## Was die Sperre kann und was nicht

Die Installation allein schaltet die Sperre nicht ein, das macht erst `einrichten` je Projekt. Danach liest sie jeden Bash- und PowerShell-Befehl, bevor er läuft. Sie stoppt zum Beispiel rekursives Löschen, `git reset --hard`, erzwungenes Pushen und Zugriffe auf `.env`. Startet sie nicht, wird der Befehl blockiert.

- Sie schützt vor Versehen, nicht vor Absicht. Ein Skript, das selbst löscht, erkennt sie nicht.
- Sie stoppt manchmal zu viel, etwa wenn ein gesperrter Befehl nur in einem Text vorkommt.
- Sie ersetzt keine Datensicherung, keine getrennten Zugänge und keine Sandbox.

Eigene Regeln: Liste `REGELN` in `sperre.py` ergänzen, dazu je ein Beispiel, das gestoppt wird, und eins, das durchkommt.

## Im Team anpassen

Repo in das eigene Git übernehmen, dort ändern und von dort installieren, zum Beispiel aus GitLab:

```
/plugin marketplace add https://gitlab.example.com/team/agenten-starter.git
```

Firmeninternes gehört nur in diese eigene Fassung.

## Tests

```
python -m unittest discover -s tests
```
