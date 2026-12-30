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

Prüfe den Entwurf:

- **Schummelprobe:** Wie ließe sich die Zahl verbessern, während die Arbeit schlechter wird? Ergänze eine zweite Größe, die das zeigt.
- **Verzögerung:** Greife erst wieder ein, wenn die Wirkung des letzten Eingriffs messbar sein kann.
- **Flattern:** Setze für Ein- und Ausschalten verschiedene Schwellen.
- **Fehlende Daten** sind „unbekannt“, nie „in Ordnung“.

Fertig, wenn einmal vorgeführt ist, dass ein schlechter Wert den Eingriff auslöst.

Für den Anfang genügen drei Größen: Zeit bis zur übernommenen Änderung, Nacharbeit nach der Prüfung, Kosten je übernommener Änderung.
