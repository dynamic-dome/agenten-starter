---
name: einrichten
description: Richtet ein Projekt für die Arbeit mit Coding-Agenten ein, mit Fragen zu Daten und Freigaben, kurzer CLAUDE.md und einer Befehlssperre samt Gegenprobe. Nutzen, wenn ein Projekt neu mit Claude Code gestartet oder eine vorhandene Einrichtung geprüft werden soll.
---

# Einrichten

Ziel ist die kleinste Einrichtung, mit der ein Team sicher anfangen kann. Vorlagen liegen in `${CLAUDE_SKILL_DIR}/vorlagen/`.

## 1. Datenfreigabe klären

Frage zuerst, noch bevor du Projektdateien öffnest: Welche Daten dieses Projekts darf dieses Modell sehen (Quellcode, Tickets, Protokolle, Kundendaten), und mit welchem Konto?

Fertig, wenn der Quellcode ausdrücklich freigegeben ist. Bis dahin arbeite nur mit erfundenen Beispielen.

## 2. Bestand lesen, dann fragen

Lies im freigegebenen Umfang `CLAUDE.md`, `AGENTS.md`, `.claude/`, README, Build- und CI-Dateien. Vorhandene Regeln des Teams haben Vorrang vor diesem Paket.

Frage danach nur, was dort nicht steht, eine Frage nach der anderen:

1. Was darf ein Agent allein, was braucht einen Menschen?
2. Wer prüft Änderungen, und wie kommen sie in den Betrieb?
3. Wie heißen Start-, Test- und Prüfbefehl, und worauf greifen sie zu?

Fertig, wenn jede Frage eine Antwort hat oder als „offen, zuständig: …“ notiert ist.

## 3. Sperre einbauen

1. Prüfe `claude --version`: Die Sperre braucht mindestens 2.1.295. Ältere Versionen lassen bei einer kaputten Sperre alles durch, dann erst aktualisieren.
2. Kopiere `vorlagen/sperre.py` nach `.claude/hooks/sperre.py`. Gibt es dort schon eine Datei, lass sie stehen und frage, wie beide zusammengehen.
3. Übernimm `vorlagen/settings.json` nach `.claude/settings.local.json`. Diese Datei gilt nur für diese Person und gehört nicht ins Repo. Eine vorhandene Datei ergänzen, nie ersetzen. Claude Code fragt vor dem Schreiben nach. Lehnt der Mensch ab, ist die Sperre nicht aktiv.
4. Prüfe, welcher Aufruf hier Python startet (`python3` oder `python`), und trage ihn bei `command` ein.

Für das ganze Team kommt die Sperre erst nach einer Probezeit und mit dessen Zustimmung in `.claude/settings.json`. Dann müssen Python-Aufruf und Claude-Code-Version auf allen Rechnern passen, sonst ist dort jeder Shell-Befehl blockiert oder die Sperre wirkungslos.

## 4. Gegenprobe

Eine eingerichtete Sperre gilt erst, wenn sie nachweislich gestoppt hat. Bitte den Menschen, Claude Code im Projekt neu zu starten, dann:

| Probe | Erwartet |
|---|---|
| `git status` | läuft |
| `git reset --hard --gegenprobe` | gesperrt (die Option gibt es nicht, auch ohne Sperre ginge nichts verloren) |
| `command` auf `gibt-es-nicht` ändern, neu starten, `git status` | gesperrt mit dem Hinweis `onFailure`; danach zurückändern und neu starten |

Die dritte Probe zeigt, dass eine Sperre, die nicht startet, trotzdem stoppt. Die Änderung macht der Mensch, weil die Sperre in diesem Moment auch dich aufhält.

Fertig, wenn alle drei Proben wie erwartet ausgehen. Weicht eine ab, melde die Einrichtung als unfertig.

## 5. Regeldatei schreiben

Fülle `vorlagen/CLAUDE.md` aus und lege sie ins Projekt. Höchstens eine Seite. Gibt es schon eine, schlage Ergänzungen vor und warte auf Zustimmung.

Sieh vor dem ersten Lauf eines Befehls nach, was er tut und welches Ziel er trifft. Was ausliefert oder eine echte Datenbank berührt, startet nur ein Mensch.

Fertig, wenn jeder genannte Befehl gelaufen oder als „ungeprüft“ markiert ist.

## 6. Abschluss

Zeige dem Menschen: angelegte Dateien, Ergebnis der Gegenprobe, offene Fragen mit Zuständigen. Weitere Bausteine kommen erst dazu, wenn dasselbe Problem dreimal aufgetreten ist.
