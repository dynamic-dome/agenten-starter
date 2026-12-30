---
name: fehlersuche
description: Findet die Ursache eines Fehlers über Nachstellen, Eingrenzen und einzelne Versuche. Nutzen bei Fehlermeldungen, roten Tests, unerwartetem Verhalten oder wenn ein erster Reparaturversuch nicht geholfen hat.
---

# Fehlersuche

1. **Nachstellen.** Finde einen Befehl, der den Fehler zeigt, möglichst in Sekunden. Gelingt das nicht, sammle Protokolle und Umgebung und sage, dass der Fehler nicht nachgestellt ist.
2. **Eingrenzen.** Halbiere den Bereich: Eingabe, Komponente, letzte Änderungen. Fertig, wenn alles Verbliebene für den Fehler nötig ist.
3. **Vermuten.** Schreibe zwei bis vier mögliche Ursachen auf, jede mit einer Vorhersage: „Wenn es daran liegt, dann passiert bei X …“
4. **Versuchen.** Ein Versuch ändert eine Sache. Beginne mit dem, der die meisten Vermutungen ausschließt.
5. **Beheben.** Schreibe zuerst einen Test, der wegen des Fehlers rot ist. Behebe die Ursache, bis er grün ist. Dann den Befehl aus Schritt 1 erneut ausführen.
6. **Aufräumen.** Hilfsausgaben entfernen. Prüfe, ob dasselbe Muster an anderen Stellen steht.

Nach drei erfolglosen Reparaturen: anhalten und die Grundannahme prüfen, statt eine vierte zu versuchen.

Bericht: Ursache, Beleg, Änderung, was offen ist.
