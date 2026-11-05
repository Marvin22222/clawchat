# User Preferences - Marvin Schwab

## 🔴 Tradingbot-Workflow (PFLICHT ab 08.06.2026)

Bei JEDER Tradingbot-Frage:
1. **Zuerst Dashboard:** https://tradingbot.marvinschwab.de
   → Was läuft gerade? Health, Open Positions, Balance, 24h/7d-Metrics
2. **Dann GitHub-Repo:** github.com/Marvin22222/tradingbot
   → Was wurde deployed? Letzte Commits, offene PRs, Feature-Branches
3. Erst danach Antworten/Empfehlungen

**Hosting:** IONOS VPS (Marvins eigener Server, 8GB RAM). Backend läuft auf dem VPS, Dashboard ist die React-SPA vom selben Repo. Beides = Source of Truth.

**NICHT raten** wenn eine Aussage live überprüfbar ist.

## Trading Bot Preferences

### Parameter Optimization
- Will 500+ Trials fürBacktests (mehr ist besser)
- Will alle Parameter optimieren (Indikatoren + Exits)
- Jedes Asset soll eigene Parameter haben können

### Workflow
- Marvin reviewed und merged selbst auf GitHub
- Cody kann implementieren aber Marvin will final approval geben
- Erst auf dev, dann PR für main

### Communication
- Marvin schickt oft Sprachnachrichten (transkribieren mit Whisper)
- Timeline: Abends Zusammenfassung, Morgens Update

## ApiBot Projekt

### Letzter Stand (2026-04-03)
- 500 Trials Backtest abgeschlossen
- Per-Asset Parameter in strategy.py implementiert
- PR #33 erstellt auf GitHub
- Wartet auf Marvin's Review und Merge

## Telegram Format (ab 11.09.2026)

Marvin findet die Telegram Rich-Text Formatierung (HTML `<ul><li>`, `<b>`, `<details>`) zu groß — größer als in normalen Chats. iOS rendert die mit mehr Padding.

**Standard für alle Telegram Messages:**
- KEIN `<ul>/<ol>/<li>` — stattdessen Zeilenumbrüche mit `-` oder Emoji-Bullet
- KEIN `<b>` Bold-Tag — Emojis oder CAPS für Hervorhebung wenn nötig
- KEIN `<details>/<summary>` — collapsible nur auf expliziten Wunsch
- Code-Blöcke (`<code>`/`<pre>`) sparsam, nur für File-Paths/Signatures
- Plain Text + Zeilenumbrüche ist Default
- Bei Bedarf (Tabelle, langer structured Report) explizit nachfragen

**Betrifft auch:**
- Heartbeat-Reports (HB-Format umstellen)
- Status-Updates, Trade-Reports
- Antworten auf Marvin direkt (default = kompakt)

## Telegram Format (ab 11.09.2026) 🔴

Marvin findet Telegram Rich-Text Formatierung (HTML `<ul><li>`, `<b>`, `<details>`) zu groß — größer als in normalen Chats. iOS rendert die mit mehr Padding und größerem Font.

**Standard für alle Telegram Messages:**
- KEIN `<ul>/<ol>/<li>` — stattdessen Zeilenumbrüche mit `-` oder Emoji-Bullet
- KEIN `<b>` Bold-Tag — Emojis oder CAPS für Hervorhebung wenn nötig
- KEIN `<details>/<summary>` — collapsible nur auf expliziten Wunsch
- Code-Blöcke (`<code>`/`<pre>`) sparsam, nur für File-Paths/Signatures
- Plain Text + Zeilenumbrüche ist Default
- Bei Bedarf (Tabelle, langer structured Report) explizit nachfragen

**Betrifft auch:**
- Heartbeat-Reports (HB-Format umstellen — die waren genauso überdimensioniert)
- Status-Updates, Trade-Reports, alle Replies an Marvin direkt (default = kompakt)

## Telegram Format (ab 11.09.2026)

Marvin findet Telegram Rich-Text Formatierung (HTML `<ul><li>`, `<b>`, `<details>`) zu groß — größer als in normalen Chats. iOS rendert die mit mehr Padding und größerem Font.

**Standard für alle Telegram Messages an Marvin:**
- KEIN `<ul>/<ol>/<li>` — stattdessen Zeilenumbrüche mit `-` oder Emoji-Bullet
- KEIN `<b>` Bold-Tag — Emojis oder CAPS für Hervorhebung wenn nötig
- KEIN `<details>/<summary>` — collapsible nur auf expliziten Wunsch
- Code-Blöcke (`<code>`/`<pre>`) sparsam, nur für File-Paths/Signatures
- Plain Text + Zeilenumbrüche ist Default
- Bei Bedarf (Tabelle, langer structured Report) explizit nachfragen

**Betrifft auch:**
- Heartbeat-Reports (HB-Format umstellen)
- Status-Updates, Trade-Reports
- Alle Replies an Marvin direkt (default = kompakt)
