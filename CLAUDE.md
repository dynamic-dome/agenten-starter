# CLAUDE.md

Öffentliches Startpaket für Claude Code. Überblick und Bedienung: `HOW-TO-USE.md`.

- Inhalte sind allgemein und frei erfunden. Keine Firmennamen, internen Adressen, echten Vorfälle oder privaten Pfade.
- Klein halten: Ein neuer Skill ersetzt einen vorhandenen oder löst ein dreimal beobachtetes Problem.
- Jede Regel in `sperre.py` hat in `tests/test_sperre.py` ein gesperrtes und ein erlaubtes Beispiel.
- Vor jedem Commit: `python -m unittest discover -s tests` und `claude plugin validate .`
- Änderungen in `docs/CHANGELOG.md` eintragen, Version in `plugin.json` erhöhen.
