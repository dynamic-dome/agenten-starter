# Offene Modelle als Helfer

Idee: Claude Code plant, verteilt und prüft. Selbst gehostete Modelle wie Qwen, Mistral oder DeepSeek übernehmen abgegrenzte Teilaufgaben. Stand der verlinkten Dokumentation: 30.12.2026.

## Drei Wege

| Weg | Stärke | Grenze |
|---|---|---|
| **A. Als Werkzeug:** Claude ruft ein kleines Skript oder einen MCP-Server auf, der das Modell fragt | Claude Code bleibt unverändert, einfach zu begrenzen | Das Modell liefert nur Text |
| **B. Als eigener Agent:** Claude startet OpenCode oder Pi mit dem offenen Modell | Der Helfer liest, ändert und testet selbst | Braucht eigene Rechte, eigene Sperren und einen getrennten Arbeitsordner |
| **C. Über ein Gateway:** Claude Code spricht direkt mit dem offenen Modell | Gleiche Bedienung | Von Anthropic [nicht unterstützt](https://code.claude.com/docs/en/llm-gateway) |

Empfehlung: mit A beginnen, B erst, wenn A an echten Aufgaben überzeugt.

## Anbindung

Viele Modellserver und Gateways (etwa vLLM, Ollama, LiteLLM) bieten eine OpenAI-kompatible Schnittstelle. Gebraucht werden Adresse, Modellname und ein Schlüssel aus einer Umgebungsvariable.

**OpenCode**, `opencode.jsonc` ([Doku](https://opencode.ai/docs/providers)):

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "providers": {
    "intern": {
      "name": "Interne Modelle",
      "env": ["INTERN_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "https://llm.example.com/v1" },
      "models": { "qwen-coder": { "name": "Qwen Coder" } }
    }
  }
}
```

Das Beispiel folgt der aktuellen Doku. Ältere Versionen nutzen andere Feldnamen, deshalb zuerst die installierte Version prüfen.

Ohne Oberfläche starten: `opencode run --model intern/qwen-coder "<Auftrag>"`. Das Modell immer angeben, sonst kann der Auftrag bei einem voreingestellten Anbieter landen.

**Pi**, `models.json` ([Doku](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/models.md)):

```json
{
  "providers": {
    "intern": {
      "baseUrl": "https://llm.example.com/v1",
      "api": "openai-completions",
      "apiKey": "$INTERN_API_KEY",
      "models": [{ "id": "qwen-coder" }]
    }
  }
}
```

Beide Beispiele folgen der Dokumentation und sind hier nicht gegen einen Server getestet.

## Vorher klären

- **Datenweg:** Dasselbe Modell kann im eigenen Rechenzentrum oder beim Anbieter laufen. Entscheidend ist, wohin die Anfrage geht und was protokolliert wird.
- **Auch Claude sieht Daten:** Was der Helfer zurückgibt, landet beim leitenden Modell.
- **Sperren gelten je Werkzeug:** Die Sperre aus diesem Paket schützt nur Claude Code, nicht OpenCode oder Pi.

## Lohnt es sich?

Zehn echte Aufgaben auswählen und jede mit drei Varianten lösen: leitendes Modell allein, kleines Claude-Modell als Helfer, offenes Modell als Helfer.

| Aufgabe | Variante | übernommen? | Nacharbeit (Min.) | Kosten gesamt |
|---|---|---|---|---|
| 1 | | | | |

Kosten gesamt heißt: Planung, Helfer, Prüfung und Wiederholungen. Gespart wird vor allem, wenn der Helfer viel liest und wenig zurückgibt. Je Aufgabentyp entscheiden, nicht für alles auf einmal.
