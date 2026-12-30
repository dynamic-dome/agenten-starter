# Beispiel: Lohnen sich Testentwürfe vom offenen Modell?

Erfundene Zahlen. Übernimm den Rechenweg, nicht die Werte.

## Die Lage

Ein offenes Modell schreibt Testentwürfe, ein Mensch prüft jeden. Pro Woche kommen etwa 20 zusammen. „Schlecht“ heißt: Der Entwurf wurde verworfen oder brauchte mehr als fünf Minuten Nacharbeit. Diese Grenze steht vor der ersten Messung fest, sonst verschiebt sie sich mit der Laune.

## 1. Ab wann lohnt es sich nicht mehr?

| Posten | Minuten |
|---|---|
| Test selbst schreiben | 10 |
| Auftrag geben und Entwurf prüfen, fällt immer an | 3 |
| Betrieb und Messung, 20 Minuten pro Woche auf 20 Entwürfe umgelegt | 1 |
| Zusatzaufwand bei einem schlechten Entwurf | 12 |

Grenzquote = (10 − 3 − 1) / 12 = **50 %**. Ist mehr als jeder zweite Entwurf schlecht, kostet der Helfer Zeit. Serverkosten kommen dazu und senken die Grenze. Bei kleinen Mengen frisst der Betrieb den Gewinn schnell auf.

## 2. Wo stehen wir?

Die ersten 20 Entwürfe werden nur gezählt: 3 schlechte, also 15 %. Bei 20 Stück ist das grob, der wahre Wert kann gut doppelt so hoch liegen. Die Schwelle aus Schritt 3 ist deshalb **vorläufig** und wird nach drei Blöcken neu gerechnet.

## 3. Ab wann eingreifen?

`python schwelle.py 20 0.15 0.5` liefert unter anderem:

| Eingriff ab | Fehlalarm je Block | an der Grenze erkannt |
|---|---|---|
| 5 von 20 | 17,0 % | 99,4 % |
| 6 von 20 | 6,7 % | 97,9 % |
| **7 von 20** | **2,2 %** | **94,2 %** |
| 8 von 20 | 0,6 % | 86,8 % |

Gewählt: 7 von 20. Ein Fehlalarm kostet hier eine Stunde Ursachensuche und eine Pause. Spät erkannt zu haben kostet weniger: Selbst wenn alle 20 schlecht sind, gehen in dieser Woche 120 Minuten gegenüber dem Selbstschreiben verloren. Deshalb zählt hier vor allem ein seltener Fehlalarm. Wo ein übersehener Fehler teuer ist, die Schwelle niedriger legen.

Die 2,2 % gelten nur, wenn die 15 % stimmen. Liegt die wahre Quote bei 30 %, schlägt die 7 in 39 % der Blöcke an, obwohl sich das Modell noch lohnt. Häufige Alarme können also auch heißen, dass die Ausgangsquote falsch war.

Jeder Block zählt für sich und beginnt wieder bei null. Beim siebten schlechten Entwurf wird sofort eingegriffen. Ein gleitendes Fenster über die jeweils letzten 20 würde viel öfter falschen Alarm auslösen.

## 4. Was passiert dann?

Der Eingriff muss die Zahl verändern können. „Team informieren“ kann das nicht.

1. Das offene Modell bekommt keine neuen Testaufträge, das leitende Modell übernimmt.
2. Eine benannte Person sieht die schlechten Entwürfe durch und sucht die gemeinsame Ursache: anderer Aufgabentyp, neue Modellversion, dünner Auftrag?
3. Genau eine Sache ändern.

**Zurück:** Das Modell löst 20 zurückgelegte Aufgaben erneut. Bei höchstens 3 schlechten geht es wieder in Betrieb. Einschalten bei 3 und Ausschalten bei 7 liegen auseinander, damit es nicht wöchentlich hin und her geht. Der Preis: Selbst ein Modell mit wieder 15 % schafft diese Hürde nur in etwa zwei von drei Versuchen.

## 5. Der ausgefüllte Entwurf

```
Frage:        Bekommt das offene Modell weiter Testaufträge?
Messgröße:    Schlechte Entwürfe je 20, vom Prüfenden beim Abschluss angekreuzt
Ausgangswert: 3 von 20
Sollwert:     bis 6 weiter, ab 7 Eingriff (Verlustgrenze: 10)
Eingriff:     Keine neuen Aufträge, Ursache suchen, eine Sache ändern (Zuständig: …)
Ausfall:      Fehlende Kreuze zählen probeweise als schlecht. Käme der Block damit auf 7,
              ist er unbekannt: innerhalb einer Woche nachtragen, sonst Eingriff
Rückweg:      Nach drei ruhigen Blöcken nur noch jeden dritten auswerten
```

## 6. Prüfen

- **Schummelprobe:** Die Quote sinkt auch, wenn Prüfende müde werden und alles durchwinken. Deshalb sieht eine zweite Person je Block fünf angenommene Entwürfe nach. Findet sie einen schlechten, wird der ganze Block neu geprüft.
- **Verzögerung:** Nach einer Änderung zählt erst der nächste volle Block. Vorher keine zweite Änderung, sonst weiß niemand, welche gewirkt hat.
- **Vorführung:** Einen Block mit 7 erfundenen schlechten Entwürfen eintragen und zeigen, dass die Aufträge wirklich stoppen. Danach entfernen.

## Kleine Mengen

Unter etwa 20 Ergebnissen im Monat trägt keine Quote. Dann jeden schlechten Fall einzeln ansehen und beim dritten mit derselben Ursache eingreifen.
