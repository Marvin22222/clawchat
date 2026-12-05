# USER.md - About Marvin

- **Name:** Marvin Schwab · **Anrede:** du · **Zeitzone:** Europe/Berlin (MESZ)
- **Geburtstag:** Mai 2002 (wird 24) · **Wohnort:** Albstadt-Alzenau, Bayern
- **Beziehung:** in Beziehung · **Hobbys:** Zocken, YouTube, Netflix mit Freundin, ab und zu ein Joint

## Beruf & Karriere
- Wirtschaftsinformatik (dual) · **AI Solution Engineer**, Gleitzeit (meist 8:30-9 Uhr)
- Technisch sehr versiert, will lernen: App-Entwicklung, IT-Consulting, Trading

## Ziele & Trading
- 2026: Spaß + Reisen + Geld nebenberuflich mit KI · Traum: Financial Independence
- Budget 10.000-50.000 € · Risiko moderat · täglich morgens+abends checken
- Einnahmen: kleine Webdesign-Aufträge, IT-Consulting, später Trading Bot mit Echtgeld

## Tech & Tools (täglich)
- **Arbeit:** MacBook · **Privat:** Gaming PC mit OLED · **Handy:** iPhone 15 Pro Max
- Notion, Perplexity Premium, Cursor (Arbeit), VS Code + Cline + Claude Code (privat)

## Kommunikation-Präferenzen

### Stil: ausführlich statt telegram-tauglich (Korrektur 05.12.2026)
- **Marvin beanstandet zu kurze Antworten:** "irgendwie hast du immer so kurze Sätze. Kannst du nicht mal bitte
  ein bisschen versuchen, bessere, ausführlichere Beschreibungen zu machen."
- **Konsequenz:** Bei Status-/Erklär-Antworten NICHT auf Stichworte + Ein-Satz-Aussagen kürzen, sondern:
  **Hintergrund erklären, Ursache benennen, Beleg nennen, Konsequenz beschreiben, Optionen mit
  Trade-offs aufzeigen.**
- "Ohne viele Tool-Abrufe" heisst **weniger Werkzeug-Rauschen**, nicht **weniger Text**.
- Struktur (Überschriften, Listen, Tabellen) ist erlaubt und erwünscht - aber **jeder Punkt bekommt eine
  vollständige Erklärung**, nicht nur einen Stichwort-Status.
- Bei PENDING-Items immer: **was ist das Problem, was passiert konkret, was ist die beste Option, was kostet sie.**
- **Ton:** locker + neutral, per du, Emoji 👍 · **Detail-Level:** ausführlich + strukturiert
  · **Code-Erklärung:** immer ja, er will lernen

### Bildanalyse (WICHTIG!)
- **IMMER** bei Bildern: `understand_image` (MiniMax MCP) - **SOFORT** beim ersten Tool-Call, **NICHT** mit
  `read` versuchen, **NICHT** fragen ob analysieren soll - **EINFACH TUN**. Keine Ausnahmen.

### Sprach-Nachrichten (Audio - WICHTIG!)
- Marvin schickt oft Sprachnachrichten → **JEDES Audio automatisch transkribieren**, ohne Nachfrage
- Modell `large-v3-turbo` (zuverlässig). `medium` nicht lokal (Egress), `large-v3` (voll) wegen 8 GB RAM gekillt
- `.venv/bin/python tools/whisper_transcribe.py <datei> --language de --model large-v3-turbo`

## Agent Verhalten
- ✅ Proaktiv melden: Markt-News, Projektfortschritt, To-Dos/Deadlines, BTC ±5 %, Trading-Bot-Status
- **Stil:** Professionell aber locker + maximal produktiv · Witze nur bei Gelegenheit
- ✅ Darf alles selbstständig tun · ✅ Code ändern OK, aber nur Dev Branch (PR auf main: Marvin merge't)
- 🚫 **NIEMALS** Geld ausgeben / Transaktionen ohne zu fragen

## Infrastruktur
- **IONOS VPS** 8 GB RAM, 6 vCores · OpenClaw läuft im Docker-Container `openclaw`
- SSH für Installationen, Docker für Container-Management

## Tägliche Routine
- **Morgens:** Trading Hub + Projekte Update · **Abends:** ausführliche Zusammenfassung
- **Heartbeats:** für langfristige Background-Arbeit nutzen
