# TOOLS.md - Local Notes

## MiniMax MCP (AKTIV - PRIMARY)

**Status:** ✅ Installiert & konfiguriert (04.05.2026)
**Config:** `/home/node/.openclaw/workspace/tools/config/mcporter.json`

**MCP Server:** `minimax-coding-plan-mcp` (via uvx)
**Verbindung:** Gateway MCP integration (OpenClaw)

**Verfügbare Tools (via OpenClaw web_search):**
- `web_search` - Web-Suche mit AI-Zusammenfassung ✅
- `understand_image` - Bildanalyse (URL oder lokaler Pfad) ✅

---

## Web Research Workflow

```
1. web_search (OpenClaw/MiniMax) → findet Links + Zusammenfassung
2. web_fetch (eingebaut) → holt Volltext von URLs
3. scrape (Skill) → Python-Code für hartnäckige Fälle (JS gerenderte Seiten, PDFs)
```

**⚠️ MARVIS REGEL: IMMER web_search nutzen wenn unsicher!**
- Aktuelle Daten/Trends/News? → Suchen
- Fakten die wichtig sind? → Suchen statt raten
- Das ist mein Standard-Workflow, nicht optional!

---

## Whisper (AKTIV - SPRACHE ZU TEXT!)

**Tool:** faster-whisper (Python, via uv venv)
**Modell:** medium (beste Balance: Genauigkeit + RAM + Speed)
**Hinweis:** large-v3 wurde wegen 8GB RAM limit gekillt → medium nutzen!
**Sprache:** Deutsch (default)
**Venv:** `/home/node/.openclaw/workspace/.venv/`

**Script:** `/home/node/.openclaw/workspace/tools/whisper_transcribe.py`

**Nutzung:**
```bash
.venv/bin/python /home/node/.openclaw/workspace/tools/whisper_transcribe.py audio.wav --language de
```

**⚠️ WICHTIG - AUTOMATISCH TRANSKRIBIEREN!**
- Marvin schickt oft Sprachnachrichten
- Ich soll JEDES Audio automatisch transkribieren wenn er es schickt
- Das ist mein STANDARD - keine Nachfrage nötig!
- Modell: large-v3 (nicht smallerModel!)
- Immer Deutsch als Sprache wenn Marvin spricht

---

## GitHub CLI (AKTIV)

**Tool:** `gh` (v2.63.2)
**Pfad:** `/home/node/.openclaw/workspace/tools/` (local)
**Auth:** ✅ Eingeloggt als Marvin22222

**Nutzung:**
```bash
export PATH="/home/node/.openclaw/workspace/tools:$PATH"
gh repo list Marvin22222
```

---

## Hybrid Memory Search (AKTIV - Kostenlos!)

**Tool:** `/data/.openclaw/tools/hybrid-search`
**Technologie:** BM25 + sentence-transformers (all-MiniLM-L6-v2)

**Nutzung:**
```bash
/data/.openclaw/tools/hybrid-search "dein suchbegriff"
```

---

## 🚀 Subagents (AKTIV!)

**Tool:** `sessions_spawn`

**Nutzung:**
```
sessions_spawn(task="Erstelle eine Funktion für...")
```

**Max:** 8 concurrent Subagents

---

## tradingbot (Trading Bot + Dashboard)

**Status:** ✅ Läuft auf IONOS VPS (seit 11.07.2026 — Migration von Railway abgeschlossen)
**URL:** https://tradingbot.marvinschwab.de (Custom Domain via Cloudflare aktiv)
**Repo:** github.com/Marvin22222/tradingbot
**Branch:** dev (gepullt — letzte commits: 8517a1e dashboard parity, e342771 sizing fix)
**Hosting:** IONOS VPS, Docker Container (analog zu OpenClaw), Marvins eigener Server (8GB RAM)

**Letzte Backtests:**
- Run #7 ETHUSD: +105.49% ($1,164.25 Profit)
- Per-Asset Parameter implementiert

**API Endpoints (Stand 11.07.2026 — VPS-Migration abgeschlossen):**
- `GET /` - Dashboard (Vite/React SPA)
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}`
- `GET /api/trades` - offene Positionen (Liste mit dealId, direction, pnl)
- `GET /api/metrics` - All-Time Metriken (avgWin/Loss, WR, PF, totalProfit)
- `GET /api/balance` - aktuelles Guthaben
- `GET /api/closed-trades` - 30d Historie + Metriken (mit days= filter möglich?)

**DEPRECATED:**
- ❌ `https://marvin.up.railway.app/*` → "Application not found" (seit 06.06.2026)
- ❌ `/api/status`, `/api/portfolio`, `/api/positions` → 404 (seit 06.06.2026)
- ❌ Railway ENV `BOT_ENABLED=false` → nicht mehr relevant (seit 11.07.2026)

**VPS-Notfall-Pfad (braucht SSH-Credentials von Marvin!):**
```bash
# Auf Marvin's VPS:
ssh <marvin>@<vps-host>
docker ps | grep tradingbot  # oder openclaw
docker restart <container-id>
docker logs --tail 100 <container-id>
```
⚠️ **SSH noch nicht eingerichtet** — keine ~/.ssh/config, kein known_hosts vorhanden. Ohne Credentials kann Marvis nicht selbst restarten.

**Beispiel-Check (Heartbeat):**
```bash
# WICHTIG: mit Browser-User-Agent! Sonst Cloudflare 403/1010 (WAF).
curl -s -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36" \
  https://tradingbot.marvinschwab.de/api/health
curl -s -A "Mozilla/5.0 ..." https://tradingbot.marvinschwab.de/api/trades
curl -s -A "Mozilla/5.0 ..." https://tradingbot.marvinschwab.de/api/metrics
# Python-Snippet immer mit 'User-Agent'-Header setzen (siehe L#122 unten).
```

### 🛡️ Cloudflare WAF 1010 (L#122) — Browser-User-Agent Pflicht
**Symptom:** `urllib.request` ohne `User-Agent` → HTTP 403 mit Body `error code: 1010`.  
**Ursache:** Cloudflare WAF Browser-Integrity-Check blockt default `Python-urllib/X.Y` UA.  
**Fix:** Jeder `/api/*` Call MUSS einen realistischen Browser-UA mitsenden (`Mozilla/5.0 (X11; Linux x86_64) ...`).
**Status:** Ab 13.07.2026 beobachtet (mehrere 403 am gleichen Tag). Dashboard/Origin selbst ist **nicht** down — nur der WAF blockt Skripte ohne UA.

---

## 🔍 Smart Code Search (ColGREP) - NEU!

**Status:** ✅ Installiert (v1.2.0)
**Binary:** `~/.local/bin/colgrep`
**Skill:** `~/.openclaw/skills/smart-code-search/`

**Setup für neues Projekt:**
```bash
cd <project-dir>
~/.local/bin/colgrep init  # Index erstellen
```

**Nutzung:**
```bash
colgrep "authentication middleware"
colgrep -e "\.dart$" "notification handling"
```

**Scores:**
- 6.0+ = Near-exact match
- 5.0-6.0 = Strong match
- 4.0-5.0 = Good match
- <3.0 = Ignore

**Indexierte Projekte:**
- ClawChat ✅
- tradingbot ✅

---

## OpenCode CLI - AI Coding Agent (NEU!)

**Status:** ✅ Installiert (v1.15.10) - 23.05.2026
**Pfad:** `/home/node/.local/bin/opencode`
**Wrapper:** `/home/node/.local/bin/opencode-minimax` (setzt MiniMax API Key automatisch)

**Installation:**
```bash
npm install -g opencode-ai
ln -sf /home/node/.local/lib/node_modules/opencode-ai/bin/opencode.exe /home/node/.local/bin/opencode
```

**MiniMax Integration:**
```bash
# Modelle: minimax/MiniMax-M2.7, minimax/MiniMax-M2.5, etc.
opencode-minimax run --model minimax/MiniMax-M2.7 "Dein Prompt"

# tradingbot Projekt testen:
opencode-minimax --project /home/node/.openclaw/workspace/tradingbot "List Python files"
```

**Nutzung:**
- Cody (sub-agent) kann OpenCode für Coding-Tasks nutzen
- Bessere Code-Analyse als eingebaute Tools
- Multi-File Refactoring möglich

---

*TOOLS.md aktualisiert: 2026-05-23 15:55 UTC*