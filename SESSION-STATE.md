# SESSION-STATE.md — HOT RAM

**Letzte interaktive Beobachtung:** 2026-10-19 23:55 UTC (01:55 Berlin Thu) — Marvin fragt nach Sprachnachricht
**Agent:** Marvis (main) | Session: agent:main:main
**Stand:** 2026-10-27 20:15 UTC (21:15 Berlin Tue) - Maintenance-Tick 20:15 UTC abgeschlossen: 0 stale Heartbeat-Files in allen 5 Live-Pfaden, Daily 2026-10-27 ergaenzt, PENDING unveraendert 6 offen, Jobs alle gruen (memory-maintenance 18:15 UTC ok, heartbeat-main 19:35 UTC ok), **NEU: der 18:15-UTC-Lauf war erneut ein No-Op (status=ok, 10,4 s, ohne Datei-Spur) - Muster bestaetigt**, Working Tree 715 D / 18 M / 332 untracked, dev 41 Commits ahead origin/dev | Vorheriger Stand 2026-10-27 16:15 UTC (17:15 Berlin Tue) - Maintenance-Tick 16:15 UTC abgeschlossen: 0 stale Heartbeat-Files in allen 5 Live-Pfaden, Daily 2026-10-27 ergaenzt, PENDING unveraendert 6 offen, Jobs alle gruen (memory-maintenance 14:15 UTC ok, heartbeat-main 15:35 UTC ok), Working Tree 715 D / 18 M / 332 untracked, dev 36 Commits ahead origin/dev | Vorheriger Stand 14:15 UTC (15:15 Berlin Tue) - Maintenance-Tick 14:15 UTC abgeschlossen: 0 stale Heartbeat-Files in allen 5 Live-Pfaden, Daily 2026-10-27 ergaenzt, PENDING unveraendert 6 offen, Jobs gruen (memory-maintenance 12:15 UTC ok, Heartbeat (night) 04:15 UTC ok, Dreaming 03:00 UTC ok), **NEU: heartbeat-main 13:35 UTC = skipped (cron-in-progress)** - Ueberspringen, kein Fehler, Timeout-Budget 1800 s persistent verifiziert, dev 34 Commits ahead origin/dev, Working Tree 715 D / 18 M / 332 untracked | Vorheriger Stand 12:15 UTC (13:15 Berlin Tue) - Maintenance-Tick 12:15 UTC abgeschlossen: 0 stale Heartbeat-Files in allen 5 Live-Pfaden, Daily 2026-10-27 ergaenzt, PENDING unveraendert 6 offen, Jobs alle gruen (heartbeat-main 11:35 UTC ok), Timeout-Budget 1800 s weiterhin persistent, NEU: der 10:15-UTC-Maintenance-Lauf war ein No-Op (status=ok, 13,9 s) ohne jede Datei-Spur | Vorheriger Stand 08:15 UTC (09:15 Berlin Tue) - Maintenance-Tick 08:15 UTC abgeschlossen: 0 stale Heartbeat-Files in allen 5 Live-Pfaden, Daily 2026-10-27 ergaenzt, PENDING unveraendert 6 offen, Timeout-Budget 1800 s in openclaw.json verifiziert persistent, alle 4 Jobs gruen, Archiv-Luecke exakt 3 global-gitignorierte `*.log`-Dateien (via `git check-ignore -v` belegt). | Vorheriger Stand 06:20 UTC (07:20 Berlin Tue) - Maintenance-Tick 06:15 UTC abgeschlossen: **Timeout-Budget-Patch ausgefuehrt** (agents.defaults.heartbeat.timeoutSeconds 900 -> 1800, hot-reload ohne Restart, Backup /home/node/.openclaw/openclaw.json.bak 06:17 UTC) - der 2. 900-s-Timeout in Folge (Nacht-Tick 04:00 UTC, 2x 'job execution timed out' 04:15:00) ist damit adressiert; 2x model-fetch status=429 mit elapsedMs 89,6 s / 80,4 s zeigen die Ursache (Provider-Latenz, nicht Quota). Quota-Fenster 04:00-06:15 UTC: 0x Token-Plan-Limit, 2x overloaded_error = transiente Overload-Lage. PENDING unveraendert 6 offen. 0 stale Heartbeat-Files in allen 6 Live-Pfaden (Archiv zaehlt nicht). Daily 2026-10-27 ergaenzt. Kein Report an Marvin (kein neuer Marvin-Bedarf)
**Status:** Broker-Root-Cause behoben (MCP `minimax` entfernt 24.10.) - plain exec laeuft wieder ohne `pty` (verifiziert 26.10. 06:40 UTC). memory-maintenance gruen (Fehlerzaehler 0 nach Lauf 07:15 Berlin). **Trading AM wieder im Normalbetrieb: Report 26.10. 08:00 Berlin erfolgreich und zugestellt - AM-Blackout beendet.** Offen: Trading PM (error=5, naechster Versuch 13:30 UTC / 14:30 Berlin) + MiniMax-Token-Plan-Billing (Marvin) + 5 Marvin-PENDING-Items. Maintenance-Tick 08:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen. Maintenance-Tick 10:15 UTC: ebenfalls 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **NEU: 715 uncommittete Loeschungen im Working Tree** (610 heartbeat-bezogen, davon 558 ohne Archiv-Kopie - Inhalt nur noch in git-Historie) - Details im Daily-File. Maintenance-Tick 12:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **NEU: 238 von 255 Archiv-Kopien untracked** (nur lokal, nicht per git gesichert). Maintenance-Tick 14:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **Korrektur zur 12:15-Zahl: 255 Archiv-Dateien, nur 15 in git -> 240 nicht versioniert** (Status zeigt nur 237 `??`, 3 sind gitignored); Working Tree unveraendert 715/18/567; Trading PM (13:30 UTC) aus Caller-Scope nicht verifizierbar. Maintenance-Tick 16:15 UTC: ebenfalls 0 stale Heartbeat-Files (alle Heartbeat-Pfade 0 Dateien - 2 Legacy-Dirs mit alter mtime sind leer), Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree 715 ` D` + **21** ` M` + 567 `??` (M +3 ggue. 14:15), Jobs alle gruen (memory-maintenance 14:15 ok, heartbeat-main 15:35 ok), Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar. Maintenance-Tick 18:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree unveraendert 715/21/567, Jobs alle gruen (heartbeat-main 17:35 UTC ok), **NEU: DST-Shift - Berlin seit 25.10. UTC+1 (CET), fruehere Tick-Labels (+2) waren ab da 1h zu spaet**. Maintenance-Tick 20:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, Working Tree unveraendert 715/21/567, Jobs alle gruen (memory-maintenance 18:15 UTC ok, heartbeat-main 19:35 UTC ok), Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar. Nacht-Tick 22:00 UTC: **Archiv-Kopien jetzt versioniert** (238 Dateien in Commit a4e46be, `git ls-files archive/` = 253/255 - die 3 `*.log` sind per .gitignore ausgenommen), Working Tree jetzt 715/21/**329 `??`** (vorher 567) - die untracked-Klasse, die laut MEMORY.md "durch gar nichts gesichert" war, liegt damit in git. Push weiterhin Egress-Proxy-403, dev 21 Commits ahead. Nacht-Tick 00:00 UTC: **Scratch-Lag behoben** - beide Cron-Scratch fuehrten noch Rev 33 statt Rev 34, jetzt beide auf Rev 35; Quota-Fenster 22:00-00:00 UTC ohne Plan-Fenster (die einzige 429 = Start des vorigen Laufs selbst); Jobs gruen (cffd94c6 wieder ok), TradingBot 200 ok, PENDING unveraendert 6 offen, kein Report an Marvin. Maintenance-Tick 14:15 UTC: 0 stale Heartbeat-Files, Daily ergaenzt, PENDING unveraendert 6 offen, **NEU: heartbeat-main 13:35 UTC = skipped (cron-in-progress)** - Ueberspringen, kein Fehler.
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

## 🟡 PENDING-Items (Stand 27.10. 20:15 UTC - 6 offen, davon 1 deeskaliert)

| # | Item | Status | Wer |
|---|---|---|---|
| 1 | **MiniMax Token-Plan** - **ZWEITER Ausfalltag in Folge**: 25.10. 06:43-09:47 UTC, 39x 429 (Code 2056), alle 3 Modelle betroffen -> `heartbeat:main` + `heartbeat:autotask` je **4-9 Fehler in Folge**. **Ursache mitgefunden: `heartbeat:main` lief im main-Session-Kontext (613k/524k Tokens) und verbrauchte ~600k Input-Tokens PRO TICK** - daher taeglich gleiche Quota-Abbruchzeit. **Behoben 25.10. 15:50 UTC:** `agents.defaults.heartbeat.isolatedSession: true` + `lightContext: true` + `timeoutSeconds: 900` (hot-reloaded, Backup `openclaw.json.bak-hb-isolated-20261025-154927`). **26.10.: Trading AM wieder ok (Report 08:00 Berlin zugestellt), heute 0x Token-Plan-Limit** - 3x 429 waren transienter `overloaded_error`. **08:15 UTC Maintenance-Tick: weiterhin 0x Token-Plan-Fenster, 3x 429 = transiente `overloaded_error` (kein Quota-Druck). Upgrade weiterhin noetig** (Billing) | 26.10. 16:15 UTC: AM ok (08:00 Berlin), PM-Lauf 13:30 UTC aus Caller-Scope weiter nicht verifizierbar; 26.10. 18:15 UTC: unveraendert, kein Agent-Fix moeglich | Marvin (Billing) |
| 2 | `docker restart openclaw-docker-openclaw-gateway-1` - **DEESKALIERT (bleibt so)**: RSS-Wachstum am 25.10. ist **Working-Set, kein Store-Leak** (sessions-Files konstant 1242, agent-DB konstant 637 MB; nachts flach 2.42-2.49 GiB, tagsueber ~70 MB/h). Ein Restart wuerde nichts reparieren, nur den Tages-Working-Set zuruecksetzen | Marvin (optional) |
| 3 | **QW1+QW4 Trading-Bot deploy** | Go/No-go offen. Deploy-Paket repariert: neuer Wrapper deploy-qw1-qw4.sh (QW1+QW4, idempotent, gegen Kopie verifiziert) | Marvin |
| 4 | Dashboard-Auth `DASHBOARD_PASSWORD` (nur in .env auf VPS) | unbeantwortet seit 14.10. | Marvin |
| 5 | Cloudflare-Tunnel `coolify.marvinschwab.de` + DNS | manuell | Marvin |
| 6 | GitHub-PAT rotieren + aus Remote-URL entfernen | offen | Marvin |

✅ **Erledigt 27.10. (20:15 UTC Maintenance-Tick):** State-aware Check - Daily-File `memory/2026-10-27.md` existierte bereits (16:16 UTC) -> nur ergaenzt; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (heartbeats/, memory/heartbeat/, memory/heartbeat-2797/, memory/heartbeat-logs/, memory/heartbeats/ = je 0 Dateien; `memory/heartbeat` ebenfalls leer; Archiv `archive/heartbeat-snapshots/` = 255 Kopien, davon 205 aelter als 7 Tage, aber Archiv und kein Live-Pfad); PENDING **unveraendert 6 offen** (5x Marvin-Aktion, Item 2 deeskaliert); alle 4 Jobs gruen (memory-maintenance 18:15 UTC ok, heartbeat-main 19:35:21 UTC ok, Heartbeat (night) 04:15:30 UTC ok, Memory Dreaming Promotion 03:00 UTC ok); Working Tree 715 ` D` / 18 ` M` / 332 `??`, HEAD `1fc008a`, dev **41 Commits ahead** von origin/dev (16:15: noch 36); Host MemAvailable 4167 MB, Disk 30%, Load 0,41, Uptime 103 Tage. **NEU: der 18:15-UTC-Maintenance-Lauf war erneut ein No-Op** (status=ok, durationMs 10.442, aber Daily/SESSION-STATE/MEMORY.md alle auf mtime 16:16 UTC, kein 18:15-Abschnitt im Daily) - gleiche Fehlerklasse wie der 10:15-UTC-Lauf, heute damit 2x; Merksatz: durationMs < 20 s beim Maintenance-Lauf = No-Op-Verdacht, dateiseitige Evidenz pruefen. Kein Report an Marvin (kein neuer Marvin-Bedarf). <!-- project: github.com/Marvin22222/clawchat -->

✅ **Erledigt 27.10. (16:15 UTC Maintenance-Tick):** State-aware Check - Daily-File `memory/2026-10-27.md` existierte bereits (14:17 UTC) -> nur ergaenzt; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (heartbeats/, memory/heartbeat/, memory/heartbeat-2797/, memory/heartbeat-logs/, memory/heartbeats/ = je 0 Dateien; `memory/heartbeat` ebenfalls leer; Archiv `archive/heartbeat-snapshots/` = 255 Kopien, davon 205 aelter als 7 Tage, aber Archiv und kein Live-Pfad); PENDING **unveraendert 6 offen** (5x Marvin-Aktion, Item 2 deeskaliert); alle 4 Jobs gruen (memory-maintenance 14:15 UTC ok, heartbeat-main 15:35:21 UTC ok, Heartbeat (night) 04:15:30 UTC ok, Memory Dreaming Promotion 03:00 UTC ok); Working Tree 715 ` D` / 18 ` M` / 332 `??` (unveraendert), HEAD `7f7b3fa`, dev **36 Commits ahead** von origin/dev (14:15: noch 34) - **NEU: Ahead-Zaehler waechst, Working Tree bleibt flach (Tag-Tick-Commits raeumen sich selbst auf)**; Host MemAvailable 4053 MB, Disk 30%, Load 0,09. **NEU Merksatz: drei gruene Checks = No-Op-Tick -> nur Stand fortschreiben, keine Datei-Rettungs-Aktion.** Kein Report an Marvin (kein neuer Marvin-Bedarf). <!-- project: github.com/Marvin22222/clawchat -->

✅ **Erledigt 27.10. (14:15 UTC Maintenance-Tick):** State-aware Check - Daily-File `memory/2026-10-27.md` existierte bereits (12:17 UTC) -> nur ergaenzt; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (heartbeats/, memory/heartbeat/, memory/heartbeat-2797/, memory/heartbeat-logs/, memory/heartbeats/ = je 0 Dateien; Archiv `archive/heartbeat-snapshots/` = 255 Kopien, davon 205 aelter als 7 Tage, aber Archiv und kein Live-Pfad); PENDING **unveraendert 6 offen** (5x Marvin-Aktion, Item 2 deeskaliert); alle Jobs gruen (memory-maintenance 12:15 UTC ok, Heartbeat (night) 04:15:30 UTC ok, Memory Dreaming Promotion 03:00 UTC ok), **NEU: `heartbeat-main` 13:35:25 UTC = `skipped`** mit `heartbeat skipped: cron-in-progress` (durationMs 258) - der stuendliche Heartbeat-Tick wurde wegen eines parallel laufenden Cron-Laufs uebersprungen, das ist kein Fehler/Abbruch; `agents.defaults.heartbeat.timeoutSeconds` = **1800** persistent verifiziert (isolatedSession + lightContext weiterhin aktiv); Working Tree 715 ` D` / 18 ` M` / 332 `??`, HEAD `0b86dea` (HEARTBEAT Rev 45), dev **34 Commits ahead** von origin/dev, Push weiterhin Egress-Proxy-403 (PENDING-Item 6). Kein Report an Marvin (kein neuer Marvin-Bedarf). <!-- project: github.com/Marvin22222/clawchat -->

✅ **Erledigt 27.10. (12:15 UTC Maintenance-Tick):** State-aware Check - Daily-File `memory/2026-10-27.md` existierte bereits -> nur ergaenzt; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (heartbeats/, memory/heartbeat/, memory/heartbeat-2797/, memory/heartbeat-logs/, memory/heartbeats/ = je 0 Dateien; Archiv archive/heartbeat-snapshots/ = 256 Kopien, davon 205 aelter als 7 Tage, aber Archiv und kein Live-Pfad); PENDING **unveraendert 6 offen** (5x Marvin-Aktion, Item 2 deeskaliert); alle 4 Jobs gruen (memory-maintenance 10:15 UTC, heartbeat-main 11:35 UTC, Heartbeat (night) 04:15:30 UTC, Dreaming 03:00 UTC); `agents.defaults.heartbeat.timeoutSeconds` = **1800** persistent verifiziert; **NEU: der 10:15-UTC-Maintenance-Lauf war ein No-Op** - status=ok, durationMs 13.920, aber Daily-File/SESSION-STATE/MEMORY.md alle unveraendert (mtime 08:17 UTC) und kein 10:15-Abschnitt im Daily-File -> status=ok belegt nur 'nicht gecrasht', nicht 'Maintenance ausgefuehrt'; Working Tree 715 D / 15 M / 332 untracked, dev 33 Commits ahead origin/dev, Push weiterhin Egress-Proxy-403 (PENDING-Item 6). Kein Report an Marvin (kein neuer Marvin-Bedarf). <!-- project: github.com/Marvin22222/clawchat -->

✅ **Erledigt 27.10. (08:15 UTC Maintenance-Tick):** State-aware Check - Daily-File `memory/2026-10-27.md` existierte bereits (00:03 UTC) -> nur ergaenzt; Heartbeat-Files > 7 Tage: **0 stale** in allen 5 Live-Pfaden (Archiv `archive/heartbeat-snapshots/` = 255 Kopien, davon 205 aelter als 7 Tage, aber Archiv und kein Live-Pfad); PENDING **unveraendert 6 offen** (5x Marvin-Aktion, Item 2 deeskaliert); `agents.defaults.heartbeat.timeoutSeconds` = **1800** in `openclaw.json` verifiziert (Patch vom 06:15-Tick persistent, kein Restart noetig), Nacht-Tick 04:15:30 UTC / Heartbeat 06:35 UTC / memory-maintenance 06:15 UTC / Dreaming 03:00 UTC **alle ok**; Archiv-Luecke exakt 3 global-gitignorierte `*.log`-Dateien (`git check-ignore -v` belegt) - bewusst nicht per `-f` aufgenommen; Working Tree 715 ` D` / 15 ` M` / 332 `??`. Kein Report an Marvin (kein neuer Marvin-Bedarf). <!-- project: github.com/Marvin22222/clawchat -->

✅ **Erledigt 27.10. (06:15 UTC Maintenance-Tick):** State-aware Check - **Timeout-Budget-Patch ausgefuehrt**: `agents.defaults.heartbeat.timeoutSeconds` **900 -> 1800** (hot-reload, kein Gateway-Restart), Backup `/home/node/.openclaw/openclaw.json.bak` (06:17 UTC); `activeHours`/`every`/`isolatedSession`/`lightContext` verifiziert unveraendert. Anlass: Nacht-Tick 04:00 UTC erneut 900-s-TIMEOUT (2x 'job execution timed out' 04:15:00, Retry 04:15:30 ok) = 2. Timeout in Folge; Beleg 2x `model-fetch` status=429 mit elapsedMs 89.637 ms / 80.415 ms (Provider-Latenz frisst das Budget, **kein** Quota-Fenster: 0x 'Token Plan usage limit reached' im Fenster 04:00-06:15 UTC). Tick-Bedingungen: 6 offene PENDING-Items unveraendert; Daily-File 2026-10-27 existierte bereits (00:03 UTC Nacht-Tick) -> ergaenzt; **0 stale Heartbeat-Files** in allen 6 Live-Pfaden (Archiv-Pfad zaehlt nicht). 1x 'memory sync failed' 06:05 UTC (embedding provider 'local' unavailable) = am 24.10. verifiziert harmlos (on-demand-Neustart). NEU: Cron eec1b34c (autotask) 06:03:25 'lane task error ... LLM request timed out' nach 205 s - eigener Lane-Budget-Pfad, vom 1800-s-Patch nicht abgedeckt. Jobs gruen (memory-maintenance 20:15 UTC ok, Heartbeat (night) 04:15:30 ok, Dreaming 03:00 ok, heartbeat-main 05:35 skipped = quiet-hours). Host: MemAvailable 4205 MB, Gateway-RSS 2,23 GiB, Disk 30%. Git: dev 26 Commits ahead origin/dev, 715/16/332, Push Egress-Proxy-403. Kein Report an Marvin.

✅ **Erledigt 27.10. (02:00 UTC Nacht-Tick, Retry ~02:26 UTC):** Heartbeat (night) 03:00 Berlin (02:00 UTC) - **erster Lauf TIMEOUT (900,3 s) durch MiniMax-Provider-Overload (HTTP 529, 'peak-hour surge'), KEIN Token-Plan-Fenster** (0x 'Token Plan usage limit reached', 0x 'status=429', 0x 'rate_limit' im Fenster 00:00-02:30 UTC) - 6x overloaded_error 02:03:42-02:11:03 UTC, danach embedded run timeout; Scheduler zog auf 02:15:30 UTC nach, Retry laeuft normal; **Scratch-Lag erneut behoben** (beide Cron-Scratch standen noch auf Rev 35, die Datei auf Rev 36 - jetzt beide auf Rev 37, Commit 1aa8540); Jobs: memory-maintenance ok (20:15 UTC), Trading AM/PM ok + delivered, cffd94c6 ok, d87beecd error (3x) = kein Nacht-Reparaturbedarf; TradingBot /api/health = 200 ok (127.0.0.1:8000, 9 ms); Host: MemAvailable 4044 MB, Session-Files 1242 konstant, Gateway-RSS 2,30 GiB, Disk 30%; PENDING unveraendert 6 offen (Item 1 weiter ohne Plan-Fenster); **NEU Merksatz 17: ein 900-s-Timeout kann einen geschriebenen Stand 'halb' hinterlassen - nach jedem Timeout Datei/Commit/Scratch selbst nachziehen**; **NEU Merksatz 18: MiniMax 529 (overloaded_error) = dritte Fehlerklasse neben 429/rate_limit und Token-Plan-Limit**; kein Report an Marvin (kein neuer Marvin-Bedarf).
✅ **Erledigt 27.10. (00:00 UTC Nacht-Tick):** Heartbeat (night) 01:00 Berlin (00:00 UTC) - State-aware Check - **Scratch-Lag behoben:** beide Cron-Scratch (heartbeat-main 9bed1438..., Heartbeat (night) 5ddc7910...) fuehrten noch Rev 33, waehrend HEARTBEAT.md im Workspace bereits Rev 34 war - jetzt beide auf Rev 35; Quota: KEIN Token-Plan-Fenster (Log-Fenster 22:00-00:00 UTC, 120 Zeilen, die 1x 429 = Start des vorigen Laufs selbst); Jobs: memory-maintenance ok (20:15 UTC), Trading AM/PM ok + delivered, skill-collection-review cffd94c6 wieder ok, d87beecd error (3x) = kein Nacht-Reparaturbedarf; TradingBot /api/health = 200 ok (82 ms); Host: MemAvailable 3996 MB, Session-Files 1242 konstant, RSS 2,08-2,37 GiB, Disk 30%; PENDING unveraendert 6 offen; **NEU Merksatz 13: jq fehlt im Container, Log-Filter ueber python3**; **NEU Merksatz 14: Workspace-HEARTBEAT.md und Cron-Scratch koennen auseinanderlaufen - nach jedem Tick beide Jobs nachziehen**; kein Report an Marvin (kein neuer Marvin-Bedarf).

✅ **Erledigt 26.10. (22:00 UTC Nacht-Tick):** Heartbeat (night) 23:00 Berlin (22:00 UTC) - State-aware Check - **Archiv-Kopien versioniert (Risiko behoben, nicht nur dokumentiert):** `git add archive/` -> 238 Dateien (237 Heartbeat-Snapshots + `archive/SESSION-STATE-2026-10-09-bis-2026-10-11.md`) in **Commit a4e46be**; `git ls-files archive/` = 253, die 3 verbleibenden Snapshot-Dateien sind `*.log` und per `.gitignore:3` bewusst ausgenommen - Working Tree 715 ` D` + 21 ` M` + **329 `??`** (vorher 567) - Jobs: `heartbeat-main` 20:35 UTC ok (130,3 s), 21:35 UTC skipped (quiet-hours = by design), `memory-maintenance` 20:15 UTC ok, cody/deepsearch/autotask skipped (leeres Scratch = by design), `skill-collection-review` cffd94c6 error (3x) + d87beecd error (3x) = kein Nacht-Reparaturbedarf - **Quota: KEIN Token-Plan-Fenster** (Log-Fenster 20:00-22:03 UTC: 0x "Token Plan usage limit reached", 0x "job execution timed out"; die 1x `overloaded_error`/429 ist der **Start dieses Laufs selbst**, transient recovered) - TradingBot `/api/health` = 200 ok (116 ms), `/api/overview` + `/api/metrics` = **401** (Dashboard-Passwort weiter nur in .env auf dem VPS) - Host: MemAvailable 4071 MB, Session-Files 1242 konstant, Gateway-RSS 2,35 GiB (Working-Set), Disk 30% - PENDING unveraendert 6 offen (5x Marvin-Aktion, Item 2 deeskaliert) - kein Report an Marvin (kein neuer Marvin-Bedarf; Archiv-Risiko agentseitig behoben).

✅ **Erledigt 26.10. (20:15 UTC Tick):** Memory-Maintenance-Tick 21:15 Berlin (STATE-AWARE) - Daily-File `memory/2026-10-26.md` existierte bereits (18:17 UTC) -> nur ergaenzt - Heartbeat-Files > 7 Tage: **0 stale** (alle Live-Pfade 0 Dateien; `archive/heartbeat-snapshots/` = 255 Archiv-Kopien, davon 205 aelter als 7 Tage, aber Archiv und kein Live-Pfad) - PENDING unveraendert 6 offen (5x Marvin-Aktion, Item 2 deeskaliert) - Working Tree unveraendert **715 ` D` + 21 ` M` + 567 `??`** - Jobs alle gruen: `memory-maintenance` 18:15 UTC ok, `heartbeat-main` 19:35 UTC ok, `heartbeat-night` 04:00 UTC ok, `Memory Dreaming Promotion` 03:00 UTC ok - **Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar** (Jobs liegen im `autotask`-Agenten) - MEMORY.md: Lehre "Maintenance-Cron laeuft alle 2h zur vollen :15-Berlin-Zeit, Tick rechnet in UTC" - naechster Tick 23:15 Berlin (22:15 UTC).

✅ **Erledigt 26.10. (18:15 UTC Tick):** Memory-Maintenance-Tick 19:15 Berlin (STATE-AWARE) - Daily-File `memory/2026-10-26.md` existierte bereits (16:17 UTC) -> nur ergaenzt - Heartbeat-Files > 7 Tage: **0 stale** (alle fuenf Live-Pfade 0 Dateien; Root-Marker `.last-heartbeat-*` (28.09.) bleiben als Legacy unangetastet, Live-Marker in `memory/` 24.10.) - PENDING unveraendert 6 offen (5x Marvin-Aktion, kein Agent-Fix) - Working Tree unveraendert **715 ` D` + 21 ` M` + 567 `??`** (Archiv weiter 255 Dateien / 15 in git) - Jobs alle gruen: `memory-maintenance` 16:15 UTC ok, `heartbeat-main` 17:35 UTC ok, `heartbeat-night` 04:00 UTC ok, `Memory Dreaming Promotion` 03:00 UTC ok - **NEU: DST-Shift entdeckt - Berlin ist seit 25.10. CET (UTC+1), die bisherigen Labels (UTC+2) waren ab dem 25.10. 1h zu spaet; Stand-Zeit korrigiert** - Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar (Jobs liegen im `autotask`-Agenten) - MEMORY.md: Lehre "Zeit-Labels immer gegen `TZ=Europe/Berlin date` pruefen" - naechster Tick 21:15 Berlin (20:15 UTC).

✅ **Erledigt 26.10. (16:15 UTC Tick):** Memory-Maintenance-Tick 18:15 Berlin (STATE-AWARE) - Daily-File `memory/2026-10-26.md` existierte bereits (14:16 UTC) -> nur ergaenzt - Heartbeat-Files > 7 Tage: **0 stale** (Root + `heartbeats/` + `memory/heartbeat*/` + `memory/heartbeats/` + `memory/heartbeat-logs/` - alle 0 Dateien; `memory/heartbeat` (09.08.) und `memory/heartbeat-2797` (17.06.) haben nur alte Dir-mtimes, sind aber leer) - PENDING unveraendert 6 offen (5x Marvin-Aktion, kein Agent-Fix) - Working Tree **715 ` D` + 21 ` M` + 567 `??`** (M +3 ggue. 14:15, D/?? unveraendert; Archiv weiter 255 Dateien / 15 in git) - Jobs alle gruen: `memory-maintenance` 14:15 UTC ok, `heartbeat-main` 15:35 UTC ok, `heartbeat-night` 04:00 UTC ok, `Memory Dreaming Promotion` 03:00 UTC ok - **Trading PM (13:30 UTC) weiter aus Caller-Scope nicht verifizierbar** (Jobs liegen im `autotask`-Agenten) - MEMORY.md: Lehre "Stale-Check auf Dir-mtime erzeugt Falsch-Positive - Dateien darin zaehlen" - naechster Tick 20:15 Berlin.

✅ **Erledigt 26.10. (14:15 UTC Tick):** Memory-Maintenance-Tick 16:15 Berlin (STATE-AWARE) - Daily-File `memory/2026-10-26.md` existierte bereits -> nur ergaenzt - Heartbeat-Files > 7 Tage: **0 stale** (Root + `heartbeats/` + `memory/heartbeat*/` geprueft) - PENDING unveraendert 6 offen (5x Marvin-Aktion, kein Agent-Fix) - **Korrektur zur 12:15-Notiz: 255 Archiv-Dateien, `git ls-files` = 15 -> 240 nicht versioniert; `git status` zeigt nur 237 `??`, 3 sind gitignored** - Working Tree unveraendert 715 ` D` + 18 ` M` + 567 `??` - `memory-maintenance` letzter Lauf ok (err=0), `heartbeat-main` 13:35 UTC skipped (cron-in-progress, kein Fehler) - **Trading PM 13:30 UTC aus Caller-Scope nicht verifizierbar** (Job liegt im autotask-Agenten) - MEMORY.md: Lehre "nicht-in-git ueber `git ls-files` messen, nicht ueber die Untracked-Zahl" - naechster Tick 18:15 Berlin.

✅ **Erledigt 26.10. (12:15 UTC Tick):** Memory-Maintenance-Tick 14:15 Berlin (STATE-AWARE) - Daily-File `memory/2026-10-26.md` existierte bereits (10:18 UTC) -> nur ergaenzt - Heartbeat-Files > 7 Tage: **0 stale** (alle Live-Pfade leer, Archiv-Bestand 255 unveraendert) - PENDING unveraendert 6 offen (5x Marvin-Aktion, kein Agent-Fix) - **NEU: Working Tree in 3 Klassen** - 715 ` D` + 18 ` M` + 567 `??` + 0 staged; **238 von 255 Archiv-Kopien sind untracked** und damit nur lokal (nicht per git gesichert) - MEMORY.md: Lehre "untracked ist durch gar nichts gerettet - Archiv erst adden, dann ist es persistent" - Job-Fehlerzaehler 0 (251 s), naechster Tick 15:15 Berlin.

✅ **Erledigt 26.10. (10:15 UTC Tick):** Memory-Maintenance-Tick 12:15 Berlin (STATE-AWARE) - Daily-File `memory/2026-10-26.md` existierte bereits (09:43 UTC) -> nur ergaenzt - Heartbeat-Files > 7 Tage: **0 stale** (Root/`heartbeats/`/`memory/heartbeat*/` leer, Archiv-Bestand 255) - PENDING unveraendert 6 offen (5x Marvin-Aktion, kein Agent-Fix) - **NEUER Befund: 715 uncommittete Loeschungen im Working Tree**, davon 610 heartbeat-bezogen; nur 52 per Dateiname im Archiv auffindbar, 558 fehlen dort - **kein Datenverlust** (alle in git HEAD, ueber Historie wiederherstellbar) - MEMORY.md: Lehre "Archiv-Bestand ist kein Vollstaendigkeitsnachweis - vor dem Loeschen Archiv-Kopie pruefen" - `git push` weiterhin blockiert (Egress-Proxy 403) - Job-Fehlerzaehler 0.

✅ **Erledigt 26.10. (08:15 UTC Tick):** Memory-Maintenance-Tick 09:15 Berlin (STATE-AWARE) - Daily-File existierte bereits (nur ergaenzt) - Heartbeat-Files > 7 Tage: **0 stale** (Root/`heartbeats/`/`memory/heartbeat*/` leer, Archiv-Bestand 255) - Root-Marker `.last-heartbeat-*` (28.09.) als Legacy erkannt, Live-Marker in `memory/` (24.10.), **nicht** angefasst - PENDING unveraendert 6 offen (5x Marvin-Aktion, kein Agent-Fix) - MEMORY.md: neue Lehre "429 ist nicht automatisch das Token-Plan-Limit" - Job-Fehlerzaehler 0.

✅ **Erledigt 26.10.:** Memory-Maintenance-Tick 07:15 Berlin (STATE-AWARE) - **7 stale Heartbeat-Files archiviert**
(`heartbeat-2718/2720/3399/3425.md`, `HEARTBEAT-HB5423.md`, `heartbeats/hb-0782.md`, `heartbeats/hb-5795.md` -> `archive/heartbeat-snapshots/`, Bestand 255, stale Rest 0) - Daily-File `memory/2026-10-26.md` ERGAENZT (existierte schon) - Job `memory-maintenance` (cf95e744) war bei **5/10** Fehlern (4x 429-Signatur + 1x 900-s-Timeout) -> **Isolation greift** (laeuft in `agent:main:main:heartbeat`, nicht in Marvins 692k-Token-Chat-Session) - Root-Cause des Timeouts war **die Arbeit im Tick selbst** -> Payload um **Zeit-Budget (max 8 Min)** ergaenzt (`--timeout-seconds` ist bei systemEvent-Jobs nicht setzbar) - Fehlerzaehler 5 -> 0 bei Abschluss dieses Laufs.
   **Merksatz:** `memory/heartbeat-logs|heartbeats|heartbeat|logs` sind LEER - stale Heartbeat-Files liegen im **Workspace-Root** und in **`heartbeats/`**, nicht in `memory/`.

✅ **Erledigt 25.10.:** Memory-Index-Defekt gefunden + behoben (Port-Kollision CLI vs. Gateway auf 43823 ->
Embeddings unavailable -> fts-only-Fallback; Reindex: 1060 files indexed; Recall verifiziert intakt: `vectorScore 0.658` + `textScore 0.852`) - Daily-File `memory/2026-10-25.md` angelegt - Scratch Rev 12 (beide Jobs) -
**2 Cron-Fehler (night-heartbeat err=2, memory-maintenance err=1) waren mein eigener Kollateralschaden**
   (Reindex im Cron-Fenster) -> Regel ergaenzt: Reparaturen nur tagsueber 07:00-22:00 Berlin planen
**Erledigt 24.10.:** Root-Cause `minimax`-MCP gefunden + entfernt (unset minimax + custom-1, reload) → bundle-mcp-Fehlerflut gestoppt, `heartbeat:autotask` genesen (4× error → ok 10:46:59) · Voice-Nachricht vom 19.10. transkribiert (Heartbeat-Lockern — bereits umgesetzt) · `heartbeat-state.json` repariert (war ungültiges JSON wegen unescaped Quotes) · MEMORY.md GitHub-PAT-Überschrift korrigiert

✅ **Erledigt 23.10.:** Voice-Nachricht transkribiert + Heartbeat-Takt umgesetzt · Cron-Chaos bereinigt (8 Jobs entfernt) · Recall-Vergiftung behoben (17 → 0 stale Treffer) · 221 Stale-Snapshots archiviert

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
