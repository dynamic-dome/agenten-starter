---
name: helfer-beauftragen
description: Schreibt Aufträge an Subagenten oder andere Modelle und wählt aus, was sich zum Abgeben eignet. Nutzen, bevor eine Teilaufgabe an einen Subagenten, ein kleineres oder ein selbst gehostetes Modell geht.
---

# Helfer beauftragen

## Abgeben oder selbst machen?

Abgeben lohnt sich, wenn die Aufgabe abgegrenzt ist, viel zu lesen und wenig zurückzumelden hat und das Ergebnis leichter zu prüfen als zu erstellen ist.

| Aufgabe | Wer |
|---|---|
| Planen, abwägen, Endprüfung | leitendes Modell |
| Suchen, zusammenfassen, einordnen, Testentwürfe | kleineres oder offenes Modell |
| Sicherheit, Datenmigration, Unumkehrbares | leitendes Modell und ein Mensch |

Vorher klären: Darf dieses Modell diese Daten sehen?

## Auftrag

Der Helfer kennt nur, was hier steht:

```
Aufgabe:    <ein Satz>
Kontext:    <Dateien, Vorwissen, bereits Ausgeschlossenes>
Grenzen:    <darf ändern / nur lesen>
Fertig:     <prüfbares Kriterium>
Abbruch:    <wann aufhören und melden>
Rückgabe:   <Format, Länge, Belege mit Datei und Zeile>
```

Nenne Beobachtungen, nicht deine Vermutung. Sonst bekommst du sie bestätigt zurück.

## Rückgabe prüfen

Die Meldung eines Helfers ist eine Behauptung. Sieh am Ergebnis selbst nach: Datei öffnen, Test laufen lassen, Zahlen nachzählen. Bei langen Listen eine Stichprobe, bei einem Fehler darin die ganze Liste.

Scheitert ein Helfer zweimal an derselben Aufgabe, übernimmt das leitende Modell. Notiere den Aufgabentyp, damit er beim nächsten Mal gleich richtig landet.
