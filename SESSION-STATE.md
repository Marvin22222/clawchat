# SESSION-STATE.md — HOT RAM

**Letzte interaktive Beobachtung:** 2026-10-19 23:55 UTC (01:55 Berlin Thu) — Marvin fragt nach Sprachnachricht
**Agent:** Marvis (main) | Session: agent:main:main
**Stand:** 2026-12-02 10:27 UTC (11:27 Berlin Mi) - **Heartbeat-Anti-Laerm umgesetzt + Gateway-Neustart verifiziert**: 7 Heartbeat-Alarme (6x 01.12. + 1x 02.12.) - **Kernursache des Laerms war die Delta-Datei**: sie speicherte Fliesstext mit laufenden Zaehlern+Zeitstempeln statt stabiler Fingerprints, dadurch war jeder Vergleich 'neu' und derselbe Befund wurde 7x gemeldet. **Fixes (alle verifiziert nach Neustart 10:23 UTC):** (1) Delta-Datei auf Fingerprints umgestellt (memory.sync='blocked:embedding-unavailable', cron.errors='none', plugin.llamacpp='drift:2026.9.6', cron.skipped='quiet-hours-by-design'); (2) beide Heartbeat-Scrapches rev 200->201 mit Fingerprint-Regel + harten Grenzen (max. 12/8 Tool-Calls, kein git/Commit/Restart, ab 6 min nur Minimum); (3) llama-cpp `idleStopMs` 600000->0 (der Idle-Stop invalidiert den **Plugin-Handle** und killt damit den Embedding-Provider); (4) `clawhub.ai` in Egress-Allowlist -> ClawHub jetzt **HTTP 200** statt 'fetch failed'. **Nachweis:** Memory-Sync-Fehler 10:22=12/min -> 10:23=2 -> danach **0**; `memory_search` liefert wieder Vektor-Scores; 13 Jobs **0 Probleme**; ClawHub 200. **Merksatz 213-216** in MEMORY.md. **PENDING weiter 5 offen** - Item 2 (DASHBOARD_PASSWORD) ist der einzige echte Hebel, Item 1 (MiniMax-Billing) der groesste.








**Status:** Broker-Root-Cause behoben (MCP `minimax` entfernt 24.10.) - plain exec laeuft wieder ohne `pty` (verifiziert 26.10. 06:40 UTC). memory-maintenance gruen (Fehlerzaehler 0 nach Lauf 07:15 Berlin). **Trading AM wieder im Normalbetrieb: Report 26.10. 08:00 Berlin erfolgreich und zugestellt - AM-Blackout beendet.** Offen: Trading PM (error=5, naechster Versuch 13:30 UTC / 14:30 Berlin) + MiniMax-Token-Plan-Billing (Marvin) + 5 Marvin-PENDING-Items. Maintenance-Tick 08:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen. Maintenance-Tick 10:15 UTC: ebenfalls 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **NEU: 715 uncommittete Loeschungen im Working Tree** (610 heartbeat-bezogen, davon 558 ohne Archiv-Kopie - Inhalt nur noch in git-Historie) - Details im Daily-File. Maintenance-Tick 12:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **NEU: 238 von 255 Archiv-Kopien untracked** (nur lokal, nicht per git gesichert). Maintenance-Tick 14:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **Korrektur zur 12:15-Zahl: 255 Archiv-Dateien, nur 15 in git -> 240 nicht versioniert** (Status zeigt nur 237 `??`, 3 sind gitignored); Working Tree unveraendert 715/18/567; Trading PM (13:30 UTC) aus Caller-Scope nicht verifizierbar. Maintenance-Tick 16:15 UTC: ebenfalls 0 stale Heartbeat-Files (alle Heartbeat-Pfade 0 Dateien - 2 Legacy-Dirs mit alter mtime sind leer), Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree 715 ` D` + **21** ` M` + 567 `??` (M +3 ggue. 14:15), Jobs alle gruen (memory-maintenance 14:15 ok, heartbeat-main 15:35 ok), Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar. Maintenance-Tick 18:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree unveraendert 715/21/567, Jobs alle gruen (heartbeat-main 17:35 UTC ok), **NEU: DST-Shift - Berlin seit 25.10. UTC+1 (CET), fruehere Tick-Labels (+2) waren ab da 1h zu spaet**. Maintenance-Tick 20:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree unveraendert 715/21/567, Jobs alle gruen (memory-maintenance 18:15 UTC ok, heartbeat-main 19:35 UTC ok), Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar. Nacht-Tick 22:00 UTC: **Archiv-Kopien jetzt versioniert** (238 Dateien in Commit a4e46be, `git ls-files archive/` = 253/255 - die 3 `*.log` sind per .gitignore ausgenommen), Working Tree jetzt 715/21/**329 `??`** (vorher 567) - die untracked-Klasse, die laut MEMORY.md "durch gar nichts gesichert" war, liegt damit in git. Push weiterhin Egress-Proxy-403, dev 21 Commits ahead. Nacht-Tick 00:00 UTC: **Scratch-Lag behoben** - beide Cron-Scratch fuehrten noch Rev 33 statt Rev 34, jetzt beide auf Rev 35; Quota-Fenster 22:00-00:00 UTC ohne Plan-Fenster (die einzige 429 = Start des vorigen Laufs selbst); Jobs gruen (cffd94c6 wieder ok), TradingBot 200 ok, PENDING unveraendert 6 offen, kein Report an Marvin. Maintenance-Tick 14:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **NEU: heartbeat-main 13:35 UTC = skipped (cron-in-progress)** - Ueberspringen, kein Fehler. Maintenance-Tick 08:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Jobs alle gruen (heartbeat-main 07:35 UTC ok), Working Tree 715 D / 18 M / 335 untracked, dev 49 Commits ahead origin/dev, Automations-Liste im Caller-Scope zeigt nur die 4 main-Jobs. Maintenance-Tick 20:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Jobs gruen (memory-maintenance 18:15 UTC ok = No-Op ohne Datei-Spur), Log-Fenster 136 Zeilen / 0 Fehler, dev 63 Commits ahead, Working Tree 715/15/335. Maintenance-Tick 08:15 UTC (29.10.): 3 Checks gruen = No-Op (PENDING unveraendert 6 offen, Daily 2026-10-29 existierte bereits, 0 stale Heartbeat-Files in allen 5 Live-Pfaden), kein Report an Marvin. Maintenance-Tick 16:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Jobs gruen, Log-Fenster 14:00-16:20 UTC = 91 Zeilen / 0 Fehler, Working Tree 715/17/339, HEAD f9ade6e, dev 80 Commits ahead origin/dev, kein Report an Marvin. Maintenance-Tick 20:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree 715 D / 17 M / 339 untracked, HEAD 500c6ff, dev 84 Commits ahead origin/dev, Jobs gruen (heartbeat-main 19:35 UTC ok).  Maintenance-Tick 08:15 UTC: 0 stale Heartbeat-Files, Daily 2026-10-30 ergaenzt, PENDING unveraendert 6 offen, Jobs gruen (heartbeat-main 07:35 UTC ok). <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 10:15 UTC: 0 stale Heartbeat-Files, Daily 2026-10-30 ergaenzt, PENDING unveraendert 6 offen, Jobs gruen (heartbeat-main 09:35 UTC ok), Working Tree 715/17/343, HEAD c7f0e6b, dev 89 ahead. <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 12:15 UTC: 0 stale Heartbeat-Files, Daily 2026-10-30 ergaenzt, PENDING unveraendert 6 offen, Jobs gruen (heartbeat-main 11:35 UTC ok), HEAD 963e277, dev 90 ahead. <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 20:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Jobs gruen (heartbeat-main 19:35 UTC ok), Log-Fenster 18:16-20:16 UTC 0x ERROR/FATAL / 0x 429 / 0x 402 / 22x memory pressure, Working Tree unveraendert 715/17/343, HEAD 09a9b2c, dev 95 ahead. <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 12:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Log-Fenster 10:16-12:16 UTC ohne Fehler, dev 101 ahead origin/dev. <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 14:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Log-Fenster 12:16-14:16 UTC 2x 429 (transient same-model retry gerettet), Trading PM 13:30 UTC ok, HEAD 35c7284, dev 103 ahead origin/dev. <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 01.11. 14:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Jobs 4/4 gruen, HEAD 1d31b14, dev 122 ahead origin/dev. <!-- project: github.com/Marvin22222/clawchat --> Maintenance-Tick 10:15 UTC (02.11.): 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Jobs 4/4 gruen (heartbeat-main 09:35 UTC ok, next 10:35 UTC), Working Tree unveraendert 715 D / 19 M / 353 untracked, dev 135 Commits ahead origin/dev. <!-- project: github.com/Marvin22222/clawchat -->
**Archiv:** Tick-Log 09.–11.10.2026 → `memory/archive/SESSION-STATE-2026-10-09-bis-2026-10-11.md` (1257 Z. / 51 KB, ausgelagert 22.10.)

---

## ✅ RESOLVED (tatsächliche Root Cause): exec-Broker (24.10.2026)
- **Symptom:** alle `exec`-Calls → `Spawn broker request capacity exceeded` (failurePhase `bridge`), global ~90 h blockiert
- **URSACHE (nicht das Netz, nicht eigene exec-Bursts):** MCP-Server `minimax` startete nie —
  `command` = `/home/node/.local/bin/uvx`, **Verzeichnis existiert nicht**, `uv`/`uvx` nirgends installiert,
  `minimax_mcp` kein Python-Paket. Jeder fehlgeschlagene MCP-Start **leakt einen Broker-Slot** → alle Spawns (auch plain exec) abgewiesen.
- **FIX 24.10. 10:43 UTC:** `openclaw mcp unset minimax` + `unset custom-1` (invalider Transport) + `openclaw mcp reload`
  → Backup `openclaw.json.bak-mcpfix-20261024-104330`
- **WIRKUNG:** `bundle-mcp`-Fehlerflut gestoppt (letzter 10:35:22) · `heartbeat:autotask` genesen (4× error → 10:46:59 `ok`)
- **REST-BLOCKADE:** In-Process-Broker-Pool bis Gateway-Neustart gesättigt → plain `exec` ohne `pty` scheitert weiter
- **Merksatz 1:** `exec` immer mit `pty: true` (bis Neustart)
- **Merksatz 2:** Bei `Spawn broker request capacity exceeded` ZUERST `openclaw mcp doctor` — ein MCP-Server mit kaputtem Binary ist ein stiller Broker-Killer
- **Merksatz 3:** Zweite Ausweichroute: `ls`-Tool (via `catalog.search("list directory entries")`) für Directory-Listings ohne exec

## ⏱️ Heartbeat-Takt (Marvins Wunsch, Voice 19.10. 23:46)
- **Tagsüber 07:00–22:00 Berlin: stündlich** (`agents.defaults.heartbeat.activeHours`)
- **Nachts 23:00–07:00: alle 2h** (Cron `Heartbeat (night)` `5ddc7910…`, `0 23,1,3,5 * * *` Europe/Berlin)
- Nacht-Ticks still — nur bei PENDING melden

**Erledigt 02.11. (20:15 UTC Maintenance-Tick):** State-aware Check = **No-Op (3 Checks gruen)** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), Daily-File `memory/2026-11-02.md` existierte bereits (nur ergaenzt), **0 stale** Heartbeat-Files in allen 5 Live-Pfaden; Jobs 4/4 gruen; 21:15 Berlin (CET, UTC+1) = keine Schlafenszeit-Sperre (23:00-07:00) -> kein neues Marvin-PENDING-Item, kein Report an Marvin. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 02.11. (18:15 UTC Maintenance-Tick):** State-aware Check = **No-Op (3 Checks gruen)** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), Daily-File `memory/2026-11-02.md` existierte bereits -> nur ergaenzt, Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden; Jobs 4/4 gruen; 18:15 UTC = 19:15 Berlin (CET, UTC+1) = keine Schlafenszeit-Sperre -> kein neues Marvin-PENDING-Item, kein Report an Marvin. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 02.11. (16:15 UTC Maintenance-Tick):** State-aware Check = **No-Op (3 Checks gruen)** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), Daily-File `memory/2026-11-02.md` existierte bereits (14:15-Tick, mtime 14:17 UTC) -> nur ergaenzt, Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (je 0 Dateien); Jobs 4/4 gruen (memory-maintenance 16:15 UTC = dieser Lauf, heartbeat-main 15:35 UTC ok, next 16:35 UTC, Heartbeat (night) 04:00 UTC ok, next 22:00 UTC, Dreaming 03:00 UTC ok, next 03.11. 03:00 UTC); Host MemAvailable 3957 MB (3,86 GiB), Load 0,06/0,13/0,16, Disk 30%, Uptime 108 Tage; Git HEAD 12b1abd (Rev 139), dev 144 Commits ahead origin/dev, Working Tree 715 D / 19 M / 359 untracked; 16:15 UTC = 17:15 Berlin (CET, UTC+1) = keine Schlafenszeit-Sperre -> kein neues Marvin-PENDING-Item, kein Report an Marvin. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 02.11. (14:15 UTC Maintenance-Tick):** State-aware Check = **No-Op (3 Checks gruen)** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), Daily-File `memory/2026-11-02.md` existierte bereits (nur ergaenzt), Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden; 14:15 UTC = 15:15 Berlin (CET, UTC+1) = keine Schlafenszeit-Sperre -> kein neues Marvin-PENDING-Item, kein Report an Marvin. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 03.11. (22:00 UTC Nacht-Tick):** State-aware Check = **No-Op mit 1 Beobachtung ohne Marvin-Bedarf** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), kein neues Marvin-Item; Log-Fenster 20:02-22:05 UTC ohne Quota-/Billing-/Auth-/Job-Fehler, 0x ERROR, 0x CRITICAL; Jobs 16/16 gruen, Host stabil (MemAvailable 3,72 GiB), TradingBot /api/health 200 ok; Beobachtung: Rev-154-Tag-Tick mit vollstaendigem Schreib-Schritt (Kette erholt), vier Maintenance-Slots 14:15-20:15 UTC nur geschrieben ohne Commit (hier nachgeholt); Nacht-Lane schreibt bewusst nicht in HEARTBEAT.md (beide Scratchs auf Rev 154). <!-- project: github.com/Marvin22222/clawchat -->

## 📋 PENDING-AKTIONEN (Stand 01.12.2026 01:15 UTC)

Die **5 offenen** Punkte mit Was/Wo/Was-wenn-nicht stehen in **`PENDING-AKTIONEN.md`**
(Workspace-Root, 133 Zeilen, live verifiziert 01.12. 01:15 UTC - Item 4 PAT abgehakt).
Reihenfolge: 1. MiniMax-Billing - 2. DASHBOARD_PASSWORD - 3. QW1+QW4 Go/No-go -
4. PAT rotieren (weitgehend erledigt 01.12., Rest: Scopes + Egress-Allowlist) -
5. Cloudflare-DNS - 6. docker restart: DEESKALIERT, nichts tun.
## 🟡 PENDING-Items (kuratiert 05.11.2026 - 6 offen, 1 deeskaliert; **Stand 01.12.2026: 5 offen** - Item 6 PAT abgehakt)

| # | Item | Status | Wer |
|---|---|---|---|
| 1 | **MiniMax Token-Plan** - **ZWEITER Ausfalltag in Folge**: 25.10. 06:43-09:47 UTC, 39x 429 (Code 2056), alle 3 Modelle betroffen -> `heartbeat:main` + `heartbeat:autotask` je **4-9 Fehler in Folge**. **Ursache mitgefunden: `heartbeat:main` lief im main-Session-Kontext (613k/524k Tokens) und verbrauchte ~600k Input-Tokens PRO TICK** - daher taeglich gleiche Quota-Abbruchzeit. **Behoben 25.10. 15:50 UTC:** ... | 28.10. 06:15 UTC | Marvin (Billing) - **29.10. 09:35 Berlin (Rev 77): Provider-Redundanz fehlt:** es existiert nur EIN MiniMax-Auth-Profil (minimax:global); ein Modell-Fallback (M3 -> M2.7) haengt am selben Konto. Echtes Konto-Failover braucht ein zweites Auth-Profil in auth.order und damit ein zweites Konto/Plan = dieselbe Billing-Frage, kein neues Ticket. **30.10. 14:15 UTC (Befund aus Log-Fenster): 402-Billing-Incident um 00:00:03 UTC** (`insufficient balance`, Code 1008) -> Nacht-Tick `heartbeat-night` brach mit `agent-runner-failure` ab, 6x `lane task error`, Auth-Profil `minimax:global` temporaer deaktiviert, Modell-Fallback auf M2.7-highspeed wirkungslos (gleiches Profil); Selbstheilung bis 04:00 UTC (ok). **Kein 429-Quota-Fenster** (`usage limit reached` 0x) - eigenes Symptom fuer dieselbe Billing-Frage; neues Signal (29.10.: 0x 402). Ein zweites Auth-Profil/Plan wuerde auch hier nicht helfen - es bleibt Billing/Top-up. |
| 2 | `docker restart openclaw-docker-openclaw-gateway-1` - **DEESKALIERT (bleibt so)**: RSS-Wachstum am 25.10. ist **Working-Set, kein Store-Leak** (sessions-Files konstant 1242, agent-DB konstant 637 MB; nachts flach 2.42-2.49 GiB, tagsueber ~70 MB/h). Ein Restart wuerde nichts reparieren, nur den Tages-Working-Set zuruecksetzen | - | Marvin (optional) |
| 3 | **QW1+QW4 Trading-Bot deploy** | Go/No-go offen. Deploy-Paket repariert: neuer Wrapper deploy | Marvin |
| 4 | Dashboard-Auth `DASHBOARD_PASSWORD` (nur in .env auf VPS) | 28.10. 20:00 UTC | Marvin |
| 5 | Cloudflare-Tunnel `coolify.marvinschwab.de` + DNS | manuell | Marvin |
| 6 | GitHub-PAT rotieren + aus Remote-URL entfernen | 29.10. 02:00 UTC | Marvin - **✅ ERLEDIGT 01.12.2026 01:15 UTC** (History-Rewrite + Force-Push in 2 Repos, Blob-Scan sauber; Token war ohnehin widerrufen; Rest optional: Token-Scopes einschraenken, Egress-Allowlist um `github.com`) |

> Volltext-Historie je Item: `memory/archive/SESSION-STATE-pending-history-2026-11.md`.
## ⚠️ Zusätzlich

- `heartbeat:main` (`632e2f6a-dd15-4630-945b-78583f568dbc`) **auto-disabled** am 20.10. 16:39 nach 10 Failures
  → `openclaw automations enable 632e2f6a-dd15-4630-945b-78583f568dbc`
- **Voice-Nachricht 19.10. 23:46 UTC** nicht transkribiert (Whisper braucht exec) — Marvin wartet auf Antwort
- Marvin-Status-Report (Bot-Status, Positionen, Kontostand, 24h P/L) seit 16.10. angefragt, unbeantwortet
- TradingBot-Audit ML-Entry-Gate produktiv? — Decision offen
- Dashboard-Auth-Code `tradingbot.marvinschwab.de` — unbeantwortet seit 14.10.

---

## 📌 FESTE IDENTIFIER

**Personen**
- Marvin Schwab · Telegram-ID `6356319296` · GitHub `Marvin22222` (ID `153914735`, `153914735+Marvin22222@users.noreply.github.com`)

**Repos**
- TradingBot: `https://github.com/Marvin22222/TradingBot` (privat, Python, default `main`)
- marvis-knowledge: `https://github.com/Marvin22222/marvis-knowledge` (Branch `master`, nicht `main!`)

**Git**
- main HEAD: `c8d513f` — Dev #59 PR #61, 2026-10-01T00:33:39Z
- `573c6915` (Dev #60) wurde überholt und ist NICHT mehr im main
- Vorgänger: `9e4de2f8` (Dev #58, letzter deploy 30.09.)

**OpenClaw**
- Version `2026.9.7` · Config `/home/node/.openclaw/openclaw.json`
- configRevision `sha256:fwte8cxgHiKE5WsANFznlm54PqFjN9SLqSF8mtNgHTo`
- `plugins.allow`: `["telegram","minimax","memory-core","llama-cpp","ollama"]`
- `memory.search`: provider `local`, model `local hybrid search`, sources `["memory","sessions"]`, citations on
- **✅ node-llama-cpp ist NICHT installiert — und wird NICHT gebraucht** (verifiziert 24.10.): `memory_search` liefert Vektor-Scores (0.68–0.72), `memory-core` hat keine llama-cpp/onnx-Dependency → lokaler Provider läuft. PENDING-Item geschlossen.

**Infra**
- Gateway-Container: `openclaw-docker-openclaw-gateway-1` · CLI: `openclaw-docker-openclaw-cli-1`
- Compose: `/root/openclaw-docker/` · network_mode host (Tailscale-Zwang)
- Tailscale: `ubuntu.taile409c1.ts.net` · Cloudflare-Domain `openclaw.marvinschwab.de`
- Container-User `node` UID 1000 → nach Host-Downloads `chown -R 1000:1000`

## 🤖 Cron-Jobs (bereinigt 23.10.)

| ID | Name | Schedule | Status |
|---|---|---|---|
| `9bed1438…` | heartbeat:main | every 1h + activeHours 07:00–22:00 | ok |
| `5ddc7910…` | **Heartbeat (night)** | cron `0 23,1,3,5 * * *` Europe/Berlin | **neu** |
| `94999598…` | heartbeat:cody | every 1h | ok |
| `baf6b320…` | heartbeat:deepsearch | every 1h | ok |
| `42a2233b…` | heartbeat:autotask | every 1h | ok |
| `cf95e744…` | memory-maintenance | every 3h | ok |
| `5219fb63…` | overnight-delivery-wakeup | cron `0 7 * * *` | ok |

**Entfernt am 23.10.:** 8 Jobs (`632e2f6a…` auto-disabled, `a6f7d403…`, `5cbcb264…`, `7827555b…`, `083ae946…`, `5f5096e7…`, `53e01d62…`, `2987e254…`)

## 📊 TradingBot (Stand letzte Verifikation 16.10.)

- URL `https://tradingbot.marvinschwab.de` · läuft bei Marvin ✅
- **L#TProxy-2:** Container kommt wegen Egress-Proxy NICHT auf die Cloudflare-Domain → **kein Outage-Indiz**, Browser-UA half nicht (Proxy-Ebene)
- Endpoints: `/api/health` · `/api/trades` · `/api/metrics` · `/api/balance` · `/api/overview` · `/api/closed-trades?days=N`
- `days=1` ist STALE/LAG → **`days=2`** verwenden; `/api/overview.realizedTotalTrades` hinkt 5–30 min nach
- Capital.com CFDs, crypto + equities (NVDA/PLTR), Mo–Fr Only für Aktien

## 📁 Research

- `research/tradingbot-profitability-2026-10-14/` — MASTER.md (4789 chars) + `01-quick-wins/COMBINED-TOP2-PATCH.md` (2908 chars)
- Top-Pick **QW1+QW4**: `min_signal_strength` 30→45 + Anti-Pump-Filter in `bot_core.py:entry_block_reason`
- Erwartung: WR +8–15%, PF +0.3–0.5, Frequenz −30–40%

## 📚 Regeln & Lessons

- **Schlafenszeit 23:00–07:00 Berlin:** Cron-Ticks als SKIP, kein Logging
- **L#Broker-Block:** bei „Spawn broker request capacity exceeded" NICHT endlos `exec` retryen → auf `read`/`write`/`edit` umschwenken
- **L#Cron-AutoDisable:** nach Infra-Störung Cron-Status prüfen; 10 Failures @ 1h ≈ 10 h Dunkelphase
- **L#HB-Scratch-Altern:** Heartbeat-Scratch-Alter prüfen (stand 21 Tage still) und gegen aktuellen Repo-Stand diffen
- **L#Proxy-Bypass:** Container-Egress ≠ Host-Egress; große Downloads am Host + `chown -R 1000:1000`
- **Exec-Output-Bug:** bei großen Outputs nach `/tmp` umleiten und separat lesen
- **HEREDOC** (`<< 'EOF'`) statt JS-Template-Literals bei Backticks im Content
- **KEINE** Änderungen an Marvins Server ohne Auftrag
- Daily-Files: `memory/YYYY-MM-DD.md` · Langzeit: `MEMORY.md` · Heartbeat-State: `memory/heartbeat-state.json`

---

*Letzte Aktualisierung: 2026-10-27 20:15 UTC (Memory-Maintenance-Tick 21:15 Berlin)*

## ✅ Memory-Maintenance-Tick 24.10. 11:47 UTC (13:47 Berlin) — abgeschlossen
- 2 stale Dateien (>7 T.) archiviert (datumspräfixiert): `heartbeat-3693.json`, `heartbeat-state.json.bak.1790221508`
- 3 Live-Marker (24 Tage alt, Stand 30.09.) auf Live-Stand aktualisiert
- Nachkontrolle: **0 stale** in Live-Pfaden · Archiv **230 Dateien** · 183 historische Daily-Files (behalten)
- `heartbeat-state.json` war **kein gültiges JSON** (Vorgänger-Bug: unescaped Quotes im `_stale_banner`) → repariert

## ✅ RESOLVED: Gateway-Memory-Pressure (critical) - 24.10. ab ~19:35 UTC
- Stand damalig: `memory pressure: level=critical rss=3.15 GiB` (11:39 UTC), Gateway 3.07 GiB RSS bei 593 MiB JS-Heap
- **Die damalige Diagnose 'nativer Leak' war falsch.** Ursache war der **Session-Store**: 7034 Transcript-Files
  (988 MB) bei nur 4 aktiven Einträgen, davon 5798 verwaiste Artefakte - die lagen auch **im Speicher**.
- **Fix:** `openclaw sessions cleanup --all-agents` (Dry-Run vorher) → 5798 Artefakte entfernt
- **Ergebnis:** RSS **3.40 → 2.05 GiB** (−0.93 GiB direkt), danach 45 Min **flach** · `MemAvailable` 2.11 → **4.4 GiB**
  · letzter `critical`-Eintrag 18:58 UTC, seither nur `warning` · alle 4 Jobs `ok` (err=0)
- **→ `docker restart` ist OPTIONAL, kein Handlungsdruck, kein OOM-Risiko.** Nur Hygiene (frischer Prozess).
- **Merksatz:** Vor der Annahme eines Prozess-Leaks erst die Datenhaltung prüfen (Store vs. Platte).

## 🧩 Offene Punkte (Code-seitig verifiziert, 24.10.)
- **ML-Entry-Gate:** Code vorhanden (`bot_core.py:317`, `ml_filter_mode` Default = `'shadow'` in `strategy_params.py:221`).
  `shadow` = **nur protokollieren, nicht blockieren**. `active` würde blockieren. Kill-Switch `ML_FILTER_MODE` (Env).
  → **Produktiv-Status auf dem VPS NICHT verifizierbar** (Dashboard-Auth + kein SSH). Lokal: nicht aktiv.
- **Repo-Stand:** lokaler Klon `dev` = `1cb0916b`, `main` = `573c6915` → **`dev` liegt HINTER `main`**.
  Das previously dokumentierte `c8d513f` existiert lokal **nicht** (kein Fetch möglich). Working Tree clean.
- **QW1+QW4:** weiterhin NICHT angewendet (`min_signal_strength` = 30, kein Anti-Pump-Filter) → Go/No-go offen.
- **Dashboard:** `/api/health` = **200 ok** (live!) · `/api/trades|metrics|overview` = **401**.
  `DASHBOARD_PASSWORD` liegt nur in `.env` auf dem VPS, nicht lokal, nicht im Secret-Store (nur `GITHUB_TOKEN`).

## Heartbeat-Tick-Regel (26.10. 10:35 Berlin, Rev 23)
- **Kein Abruf-Loop im Heartbeat-Tick:** Der 08:35-UTC-Lauf (09:35 Berlin) lief in den 900-s-Timeout, weil der Tick wiederholt `cron.runs` / `logs.tail` abriefte. Regel: max 1x `automations list` + 1x `runs` je relevantem Job, Log einmalig greppen, Rest in den Folge-Tick. <!-- project: github.com/Marvin22222/clawchat -->
- Ein verlorener Tick ist kein Systemdefekt. Timeout-Meldung ging automatisch an Marvin (08:50:23 UTC, Telegram messageId 7640). <!-- project: github.com/Marvin22222/clawchat -->
- Trading AM delivered; Trading PM error=5 (Billing, bereits gemeldet), naechster Versuch 13:30 UTC / 14:30 Berlin. Host unauffaellig (MemAvailable 4,0 GiB, 1242 Session-Files). <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 31.10. (06:15 UTC Maintenance-Tick):** State-aware Check - Daily-File `memory/2026-10-31.md` **fehlte** -> **neu angelegt**; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (heartbeats/, memory/heartbeat/, memory/heartbeat-2797/, memory/heartbeat-logs/, memory/heartbeats/ = je 0 Dateien, `find -type f -mtime +7` bestaetigt; Archiv `archive/heartbeat-snapshots/` = 286 Kopien, zaehlt nicht als Live-Pfad); PENDING **unveraendert 6 offen** (5x Marvin-Aktion, Item 2 deeskaliert) -> kein neues Marvin-Item; **NEU Watch-Item A: `Heartbeat (night)` 04:00 UTC = error `agent-tool-failure`** (consecutiveErrors=1, Backoff 30 s, Telegram-Zustellung 04:05:16 UTC messageId 7768, naechster Lauf 22:00 UTC) = Nacht-Tick-Selbstheilung-Muster wie 30.10. 00:00 UTC; **NEU Watch-Item B: Memory-Sync 06:06 UTC abgebrochen** - embedding provider `local` nicht verfuegbar (`Plugin llama-cpp was reloaded or disabled`), llama-server laeuft nicht, Vector-Index bewusst geschuetzt (kein fts-only-Fallback), 0x erfolgreicher Sync danach -> semantische Erinnerung (memory_search) eingeschraenkt, Fix = Plugin-Reload/Gateway-Restart oder Embedding-Backend pruefen; Log-Fenster 00:00-06:15 UTC = 196 JSONL-Zeilen / 0x ERROR-FATAL / 0x status=429 / 0x echte 402 / 0x job-timeout / 75x memory pressure (WARN, bekannter Working-Set); Jobs: memory-maintenance 06:15 UTC = dieser Lauf, heartbeat-main 05:35 UTC skipped (quiet-hours by design), Memory Dreaming Promotion 03:00 UTC ok, Heartbeat (night) 04:00 UTC error; Working Tree 715 ` D` / 17 ` M` / 346 `??`, HEAD 2e5fdbc, dev 96 Commits ahead origin/dev, Push-Blockade (Egress-Proxy-403) unveraendert = PENDING-Item 6; Zeitfenster 06:15 UTC = 07:15 Berlin (CET, UTC+1) = keine Schlafenszeit-Sperre (23:00-07:00); Daily-File neu + SESSION-STATE-Stand + 1 MEMORY-Zeile + Watch-Items dokumentiert. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 04.11. (06:15 UTC Maintenance-Tick):** State-aware Check = **No-Op-Tick (3 Checks gruen), kein neues Marvin-Item** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), pending-notifications leer; Daily-Datei `memory/2026-11-04.md` existierte bereits (00:00-Nacht-Tick, mtime 04:01 UTC) -> nur ergaenzt; **0 stale** Heartbeat-Files in allen 5 Live-Pfaden; **NEU Watch-Item B geschlossen** (llama-cpp local service 06:04:55 UTC gestartet, `memory_search` liefert wieder Vektor-Scores); Log-Fenster 04:00-06:15 UTC = 1x MiniMax-429 (06:01:50 UTC) -> 120-s-Idle-Timeout + auth_profile_failure_state_updated (`minimax:global`) -> Fallback auf M2.7 (200), Autotask-Lane gerettet (Send 2445); Host MemAvailable 1,80 GiB, 27x memory pressure (Working-Set); Jobs gruen (consecutiveErrors 0); TradingBot 200 ok, Watch-Item A unveraendert 404; Git HEAD bff7577, dev 171 Commits ahead origin/dev; 07:15 Berlin = keine Schlafenszeit-Sperre. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 04.11. (08:15 UTC Maintenance-Tick):** State-aware Check = **No-Op-Tick (3 Checks gruen), kein neues Marvin-Item** - PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), pending-notifications leer; Daily-Datei `memory/2026-11-04.md` existierte bereits (00:00-Nacht-Tick, mtime 06:17 UTC) -> nur ergaenzt; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden; Log-Fenster 06:15-08:17 UTC (231 JSONL-Zeilen, 0x Parse-Fehler): 0x Token-Plan-Limit, 0x status=402, 0x billing error, 0x status=429, 0x rate_limit, 0x overloaded_error, 0x auth_profile_failure_state_updated, 0x agent-runner-failure, 0x agent-tool-failure, 0x job execution timed out, 0x cron-in-progress, 0x model_fallback, 0x memory sync failed; 1x ERROR + 1x LLM-Idle-Timeout (120 s, elapsedMs 119.573) im Trading-AM-Lane (Slot 07:00 UTC, `Provider completed tool call with malformed JSON arguments`) - durch Tag-Tick Rev 156 (07:35 UTC) dokumentiert, per Send 7876 (07:48:03 UTC) an Marvin gemeldet, Recovery-Rerun laeuft -> kein neues Marvin-Item, keine Doppel-Eskalation; Jobs 4/4 gruen (memory-maintenance = dieser Lauf, Vortick 06:15 UTC ok, next 10:15 UTC), 6x Telegram-Sends im Fenster alle ok; Host stabil (MemAvailable 3,918 MB, Swap 3.014 MB, Disk 30 Prozent, Load 0,23/0,28/0,25), TradingBot /api/health 200 ok (7,4 ms), llama-cpp local service 07:5x UTC gestartet und sauber beendet -> memory_search weiterhin funktionsfaehig; Git HEAD 28ea6f0 (Rev 156), dev 174 Commits ahead origin/dev, Push-Blockade (Egress-Proxy 403) = PENDING-Item 6. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 04.11. (14:15 UTC Maintenance-Tick):** State-aware Check = **No-Op-Tick (3 Checks gruen), kein neues Marvin-Item** - (1) PENDING unveraendert **6 offen** (5x Marvin-Aktion, Item 2 deeskaliert), pending-notifications leer (0 Eintraege); (2) Daily-Datei `memory/2026-11-04.md` existierte bereits (12:15-Tick, mtime 12:18 UTC) -> nur ergaenzt; (3) Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden; Log-Fenster 12:15-14:16 UTC = 104 Zeilen ohne Quota-/Billing-/Auth-/Job-Fehler, 48x memory pressure (Working-Set, kein Store-Leak), 1x LLM-Idle-Timeout (120 s, elapsedMs 119,739) 13:32:02 UTC im Trading-PM-Lane (cron:daf7f8f3, Slot 13:30 UTC) -> transient same-model retry 1/8, Telegram-Sends 2467 + 2468 ok = Lane gerettet, kein Marvin-Bedarf; Jobs 4/4 gruen (memory-maintenance = dieser Lauf, heartbeat-main 13:35:25Z skipped = cron-in-progress, Heartbeat (night) 04:00 UTC ok, Dreaming 03:00 UTC ok), consecutiveErrors 0; Host stabil (MemAvailable 4.006 MB, Disk 30 Prozent, Uptime 110 Tage), TradingBot /api/health 200 ok; Git HEAD c86e22d, dev 179 Commits ahead origin/dev, Push-Blockade (Egress-Proxy 403) = PENDING-Item 6; 15:15 Berlin = ausserhalb der Schlafenszeit-Sperre -> kein neues Marvin-Item. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 01.12. (01:15 UTC, interaktive Session):** Security-Incident + Trading-AM-Root-Cause behoben - PAT aus der Historie von `clawchat` (oeffentlich) und `marvis-knowledge` (privat) via filter-branch-Rewrite entfernt und force-gepusht, Blob-Scan + GitHub-Contents-API bestaetigen "sauber"; Token war ohnehin widerrufen, aktives Token unbetroffen; Trading AM scheiterte seit 5 Laeufen an fehlendem `maxTokens` in der `minimax-portal`-Provider-Registry (8192-Cap -> `stopReason: length` -> `non_deliverable_terminal_turn`, 3 False Greens mit `deliverySuppressionReason: silent`), behoben durch Registry-Ergänzung (200000/524288, **Restart offen**), Modell-Pin `minimax/MiniMax-M3` + Fallbacks, und Prompt-Umbau (Report-Datei `report-trading-am.md`, Antwort max. ~1200 Zeichen, kein NO_REPLY, korrekte web_search-Argument-Form). Merksätze 201-205 in MEMORY.md. <!-- project: github.com/Marvin22222/clawchat -->

**Erledigt 02.12. (10:27 UTC, interaktive Session nach Sprachnachricht):** Heartbeat-Anti-Laerm + Embedding-Recovery - 7 Heartbeat-Alarme analysiert (6x 01.12., 1x 02.12.), Kernursache im Delta-Datei-Design (Fliesstext statt Fingerprint) gefunden und behoben; beide Scrapches auf rev 201 umgebaut (Fingerprint-Regel, Tool-Call-Budget, git/Restart-Verbot); llama-cpp idleStopMs=0 (Plugin-Handle-Invalidierung war die Ursache der 242 Memory-Sync-Fehler am 01.12.); clawhub.ai in Egress-Allowlist (ClawHub 200 statt fetch failed); Delta-Datei neu geschrieben. Ein extern ausgeloester Gateway-Neustart (10:23 UTC) unterbrach einen Subagenten ohne Ergebnis - alle Fixes ueberlebten, alle 4 Fixes nach Neustart verifiziert (Memory-Sync-Fehler auf 0, memory_search mit Vektor-Scores, 13 Jobs 0 Probleme). Merksatz 213-216 in MEMORY.md. <!-- project: github.com/Marvin22222/clawchat -->
