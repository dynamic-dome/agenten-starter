# Beispiel: ein schwacher und ein guter Auftrag

Aufgabe: herausfinden, wo ein Projekt Netzwerkaufrufe ohne Zeitlimit macht. Alles erfunden.

## Schwach

> Schau mal, wo wir Timeouts vergessen haben. Ich glaube, es liegt am Zahlungsmodul.

- **„Timeouts“** kann Netzwerk, Datenbank oder Sperren meinen. Der Helfer rät.
- **„Ich glaube, …“** lenkt. Er sucht dort zuerst, findet etwas und hört auf.
- **Kein Ende:** Niemand erkennt, ob alles durchsucht wurde.
- **Keine Rückgabeform:** Es kommt ein Aufsatz, den man nicht prüfen kann.

## Gut

```
Aufgabe:    Finde alle Aufrufe von requests.get, .post, .put, .delete und .request
            ohne den Parameter timeout.
Kontext:    Python-Projekt, Wurzel ist das aktuelle Verzeichnis. Sessions heißen im Code
            meist session oder http, deren Aufrufe zählen mit.
            Durchsuche src/ und tools/. Nicht tests/, nicht vendor/.
Grenzen:    Nur lesen. Nichts ändern, nichts installieren, keine Netzwerkaufrufe.
Fertig:     Jede Python-Datei unter src/ und tools/ wurde betrachtet. Aufrufe über
            mehrere Zeilen sind berücksichtigt.
Abbruch:    Bei mehr als 100 Treffern aufhören und die Zahl melden. Fehlt ein Ordner,
            das melden statt woanders zu suchen.
Rückgabe:   Je Treffer eine Zeile: Datei:Zeile | Codezeile wörtlich | sicher oder unsicher.
            Danach: Zahl der betrachteten Dateien, Zahl aller untersuchten Aufrufe,
            davon Treffer, mit timeout und ungeklärt.
            Keine Vorschläge. „Keine Treffer“ ist ein gültiges Ergebnis.
```

Die Vermutung zum Zahlungsmodul bleibt draußen und dient danach als Kontrolle: Steht das Modul nicht in der Liste, dort selbst nachsehen.

## Rückgabe prüfen

1. **Vollständigkeit:** Python-Dateien selbst zählen und mit der gemeldeten Zahl vergleichen.
2. **Falsche Treffer:** Fünf Zeilen öffnen. Steht der Code dort wörtlich?
3. **Fehlende Treffer:** Selbst nach `.get(`, `.post(` und den anderen suchen und mit der gemeldeten Zahl aller Aufrufe vergleichen. Die Textsuche ist grob: Sie findet auch Fremdes und übersieht umbenannte Importe. Jede größere Abweichung einzeln klären.

## Kleine Modelle

- Eine Aufgabe je Auftrag, nicht „suche und behebe“.
- Ein Modell ohne Werkzeuge kann keine Dateien öffnen: den nötigen Text mitschicken und das in `Kontext` sagen.
- Ein ausgefülltes Beispiel der Rückgabe hilft mehr als ihre Beschreibung.
- „Weiß ich nicht“ ausdrücklich erlauben, sonst wird geraten.
