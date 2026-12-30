---
name: gegenpruefen
description: Prüft eine fertige Änderung unabhängig gegen den Auftrag und belegt jedes Kriterium. Nutzen, bevor etwas als fertig gemeldet, zur Durchsicht gegeben oder ausgeliefert wird.
---

# Gegenprüfen

1. **Auftrag zuerst.** Lies die Kriterien vor der Änderung und notiere je Kriterium den wahrscheinlichsten Fehlerfall.
2. **Frischer Blick.** Bei größeren Änderungen prüft ein Subagent, der Auftrag und Diff bekommt, aber nicht deine Begründungen.
3. **Belegen.** Je Kriterium:

   | Kriterium | Probe | Ergebnis | Urteil |
   |---|---|---|---|
   | … | ausgeführter Befehl oder Handgriff | was zu sehen war | erfüllt / verfehlt / ungeprüft |

4. **Gegenfall.** Zeige mindestens einmal, dass der Test rot wird, wenn das Verhalten fehlt. Ein Test, der nie rot war, belegt nichts.
5. **Umfeld.** Lies den ganzen Diff: ungeplante Änderungen, Zugangsdaten, übrig gebliebene Hilfsausgaben.

Vor Tests mit einer Datenbank: Zeige am tatsächlich aufgelösten Pfad oder Verbindungsziel, dass es die Testdatenbank ist. Gelingt das nicht, bleiben die Tests aus.

Fertig, wenn jedes Kriterium ein Urteil mit Probe hat. „Ungeprüft“ ist ein gültiges Urteil und gehört in den Bericht.
