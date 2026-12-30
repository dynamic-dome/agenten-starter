---
name: regelkreis
description: Entwirft eine kleine Rückkopplung für Agentenarbeit mit Kennzahl, Zielwert, Eingriff und Rückweg. Nutzen, wenn sich Fehler wiederholen, Kosten beobachtet werden sollen oder unklar ist, ob eine Änderung an der Arbeitsweise geholfen hat.
---

# Regelkreis

Eine Messung ohne Eingriff ist nur ein Dashboard. Lege vor dem Bauen alle Zeilen fest:

```
Frage:        <welche Entscheidung hängt daran?>
Messgröße:    <was genau, woher, wie oft?>
Ausgangswert: <vor der Änderung gemessen>
Sollwert:     <ab wann gut, ab wann Eingriff?>
Eingriff:     <was passiert dann, durch wen?>
Ausfall:      <was gilt, wenn die Messung fehlt?>
Rückweg:      <wann wird der Regelkreis abgeschaltet?>
```

## Zahlen herleiten

Lies vor dem ersten Entwurf `${CLAUDE_SKILL_DIR}/beispiel.md`, dort ist ein Fall komplett durchgerechnet.

1. **Schlecht festlegen**, bevor gezählt wird: Woran erkennt ein Prüfender den schlechten Fall in Sekunden?
2. **Grenzquote** ausrechnen, ab der es sich nicht mehr lohnt: (Aufwand ohne Helfer − fester Aufwand mit Helfer) / Zusatzaufwand im schlechten Fall. Zum festen Aufwand gehören Prüfung, Betrieb und die Messung selbst, je Stück umgelegt.
3. **Ausgangsquote** messen. Fehlt sie, nenne sie eine Annahme und plane zuerst eine Zählphase.
4. **Schwelle** wählen, die beide trennt: `python "${CLAUDE_SKILL_DIR}/scripts/schwelle.py" <Blockgröße> <Ausgangsquote> <Grenzquote>` zeigt Fehlalarm und Erkennung. Trennt keine Zeile gut, den Block vergrößern. Eingegriffen wird, sobald die Schwelle erreicht ist, nicht erst am Blockende.

Unter etwa 20 Ergebnissen im Monat keine Quote bilden, sondern jeden schlechten Fall einzeln ansehen.

## Entwurf prüfen

- **Schummelprobe:** Wie ließe sich die Zahl verbessern, während die Arbeit schlechter wird? Ergänze eine zweite Größe, die das zeigt.
- **Verzögerung:** Greife erst wieder ein, wenn die Wirkung des letzten Eingriffs messbar sein kann.
- **Flattern:** Setze für Ein- und Ausschalten verschiedene Schwellen.
- **Wirksamkeit:** Der Eingriff muss die Zahl selbst verändern können. Eine Meldung allein kann das nicht.
- **Fehlende Daten** sind „unbekannt“, nie „in Ordnung“. Könnten sie die Entscheidung kippen, gilt der ganze Block als unbekannt.

Fertig, wenn einmal vorgeführt ist, dass ein schlechter Wert den Eingriff auslöst.

Für den Anfang genügen drei Größen: Zeit bis zur übernommenen Änderung, Nacharbeit nach der Prüfung, Kosten je übernommener Änderung.
