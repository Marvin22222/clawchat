# HEARTBEAT.md - Active Checklist

**Aktualisiert 2026-10-26 03:20 Berlin** (Scratch-Revision 19)

## Nacht-Tick 26.10. 03:00 Berlin (02:00 UTC): Trading-Report-Blackout + memory-maintenance 5/10 (Rev 19)
- heartbeat-night (5ddc7910): 23:00-Berlin-Slot = TIMEOUT nach 900 s (00:15 UTC), Backoff-Retry 01:15 Berlin
  = ok (150 s), 03:00-Berlin-Slot (dieser Lauf) sauber. Nacht-Rhythmus unauffaellig, kein Defekt.
- **NEU - die Trading-Reports kommen nicht an (Marvin-Belange):**
  - `Trading AM - Pre-Market Analysis` (1071b2bb): letzter Erfolg 24.10 06:07 UTC, 25.10 07:02 UTC Fehler
    ("Auth profile minimax:global is temporarily unavailable") -> **kein Pre-Market-Report seit 24.10.**
  - `Trading PM - Pre-US-Open Update` (daf7f8f3): **5 Fehler in Folge**, letzter Erfolg 23.10 13:35 UTC
    (24.10 3x 429 Token-Plan 2056, danach 24.10 13:39 + 25.10 13:33 auth-profile-unavailable).
    Beide Jobs deliveren an Marvins Telegram -> **kein PM-Report seit 23.10.**
  - Naechste Versuche heute 08:00 und 13:30 Berlin. Ursache = MiniMax-Quota (PENDING-Item 1) -> **Billing-Frage an Marvin.**
- **memory-maintenance (cf95e744): jetzt 5 Fehler in Folge** (25.10: 4x agent-runner-failure = 429-Signatur,
  1x 900-s-Timeout 20:44 UTC). Auto-Disable bei 10 = noch 5 Reserve, aber 8 Slots/Tag.
  Folge: **Daily-File `memory/2026-10-26.md` fehlt** (heute angelegt). Naechster Lauf 07:15 Berlin =
  erstes Reparaturfenster (07:00-22:00 Berlin).
  - **Verdacht:** der Job laeuft mit `sessionTarget: main` und verbrennt die main-Session so wie `heartbeat:main`
    es tat. Der 25.10-Fix (`agents.defaults.heartbeat.isolatedSession`) greift **nur fuer Heartbeat-Jobs**, nicht
    fuer Cron-Jobs mit `sessionTarget: main`. Tagsueber pruefen: `openclaw cron edit cf95e744 --session isolated`
    (Payload = systemEvent -> vermutlich abgelehnt, dann Config-Patch in der openclaw.json).
- `skill-collection-review` (deepsearch d87beecd): 2/2 Laeufe 25.10 22:24 UTC mit 429 gescheitert, **ein Lauf
  1.634.519 ms (27 Min)** = weit ueber Budget -> gleicher Quota-Burn vermutet.
- Host 03:15 Berlin: MemAvailable 4.01 GiB (7872 MiB total), Session-Files 1242 konstant -> kein Store-Leak.
- TradingBot `/api/health` = 200 ok. MiniMax aktuell wieder verfuegbar (dieser Tick laeuft auf M3) - die Quota
  bricht aber taeglich zur gleichen Zeit weg (24.10 12:46, 25.10 06:43 UTC).
- **An Marvin gemeldet 26.10. 03:20 Berlin** (Trading-Blackout + memory-maintenance 5/10 + Billing).
  Naechster Nacht-Tick 05:00 Berlin: **nicht erneut melden**, ausser es gibt etwas Neues.



## Nacht-Tick 26.10. 01:00-01:20 Berlin: Timeouts bei Night-Heartbeat + memory-maintenance (Rev 18)
- heartbeat-night (5ddc7910): Lauf 01:00 Berlin = TIMEOUT nach 900 s (900259 ms). Scheduler zog mit
  Backoff um 01:15:30 Berlin nach (dieser Lauf). Fehlerstreak = 1 (vorherige Laeufe ok), also aktuell
  kein Auto-Disable-Risiko.
- memory-maintenance (cf95e744): 4 Fehler in Folge = 3x agent-runner-failure (UTC 11:29 = 63 s,
  14:29 = 15 s, 17:29 = 4 s; alle vor dem Isolated-Session-Fix 15:50) plus 1x Timeout 900 s
  (UTC 20:29 = 21:29 Berlin). Auto-Disable-Schwelle 10 = noch 6 Fehler Reserve.
  Ursache der kurzen Laeufe sehr wahrscheinlich MiniMax-Quota (429, agent-runner-failure nach ~15 s).
- heartbeat-main: skipped (quiet-hours) = by design, kein Defekt. Nacht-Rhythmus unauffaellig.
- Host 01:16 Berlin: MemAvailable 4.05 GiB (7872 MiB total), Session-Files 1242 (konstant), kein Store-Leak.
- TradingBot /api/health = 200 ok. Memory-Recall gesund: memory_search liefert vectorScore 0.70 plus
  textScore 0.88 (Hybrid aktiv), Provider startet on-demand.
- Merksatz: Heartbeat- und Memory-Ticks laufen im 900-s-Budget. Ein Tick, der 15 Min braucht, ist kein
  Defekt, sondern ein zu langer Turn. Eigene Ticks unter ~5 Min halten; keine Reparaturen im laufenden
  Cron-Fenster (Reparaturen nur 07:00-22:00 Berlin).


## Takt - Marvins Wunsch (Voice 19.10. 23:46 UTC)
- **Tagsueber 07:00-22:00 Berlin: stuendlich** (Cron `heartbeat:main`, every 1h + `activeHours`)
- **Nachts 23:00-07:00 Berlin: alle 2 Stunden** (Cron `Heartbeat (night)`, `0 23,1,3,5 * * *` Europe/Berlin)
- Nacht-Ticks bleiben **still**: nur bei PENDING-Items melden, kein Logging bei unauffaelligem Lauf.

## Sommerzeit-Umstellung 25.10.2026 (Berlin jetzt +0100 = CET)
- Umstellung um 25.10. 01:00 UTC: Europe/Berlin von +0200 auf +0100.
- **Scheduler unberuehrt:** Nacht-Cron (0 23,1,3,5 * * *) und activeHours (07:00-22:00) sind Ortszeit-basiert und damit DST-robust.
- **Verifiziert 25.10. 07:35 UTC:** alle 4 Nacht-Slots (23/01/03/05 Berlin) feuern ueber die Umstellungsnacht hinweg **exakt einmal** (23:02, 01:10, 03:06, 05:07 Berlin). Keine Luecke, keine Doppelbelegung.
- **Merksatz:** Zeitangaben in Memory-Dateien immer mit `TZ=Europe/Berlin date` pruefen, nie aus UTC plus fixem Offset rechnen - der Offset wechselt zweimal im Jahr.

## KORREKTUR: RSS-Wachstum kam vom Session-Store, NICHT vom Prozess (24.10. 19:35 UTC)
- Die alte Annahme 'nativer Leak ~50 MB/30 min, Host-Restart noetig' ist **ueberholt**.
- **RSS-Trace nach dem Session-Cleanup (UTC):** 18:35 = 3.24 GiB (vor Cleanup) -> 18:41 = **2.31 GiB** ->
  18:46-19:31 **flach bei 1.99 bis 2.05 GiB**. Also **minus 0.93 GiB** direkt nach dem Cleanup und danach
  **45 Minuten flach**.
- Bei anhaltendem Leak waeren in diesem Fenster rund **+75 MB** zu erwarten gewesen. Der Wachstum ist
  **beendet**, nicht nur gebremst.
- **Ursache:** Die 5798 verwaisten Session-Artefakte lagen nicht nur auf der Platte, sondern auch **im Speicher**
  (Session-Transcript-Worker). Der Cleanup traf beide Speicherorte.
- `MemAvailable` Host: 2.11 GiB -> **4.4 GiB**. Letzter `critical`-Eintrag 18:58 UTC, seither nur `warning`.
- **Merksatz:** Vor der Annahme eines Prozess-Leaks erst die **Datenhaltung** pruefen (Store vs. Platte).
  Aufraeumen kann den scheinbaren Prozess-Leak komplett beseitigen - ganz ohne Neustart.

## Session-Store-Cleanup (24.10. 18:50 UTC)
- `agents/main/sessions` hatte **7034 Transcript-Files** (988 MB) bei nur **4 aktiven Store-Eintraegen**
  -> Folge der SQLite-Korruption vom 19.10.
- **Befehl (unterstuetzt, kein `rm`):** `openclaw sessions cleanup --all-agents --dry-run` (Vorschau),
  danach `openclaw sessions cleanup --all-agents`
- **Ergebnis:** main 5798 + cody 1 + deepsearch 0 + autotask 8 verwaiste Artefakte entfernt.
  Transcript-Files main **7034 -> 1242**
- **Sicher:** alle 4 lebenden Sessions wurden als `keep` markiert und blieben unangetastet.
  Recall verifiziert: `memory_search` 6 Treffer (score 1.0), `sessions_search` 5 Treffer.

## Deploy-Paket QW1+QW4: zwei echte Fehler gefunden (24.10. 21:05 UTC)
- **`apply-qw1-qw4.sh` ist trotz `.sh`-Endung PYTHON.** Aufruf mit `bash` scheitert:
  `syntax error near unexpected token '(' (line 4)`. Nur `python3` funktioniert.
- **Das Skript patcht NUR QW4.** QW1 (`min_signal_strength` 30 -> 45) fehlte vollstaendig - bei einem
  reinen Skript-Aufruf waere der halbe Patch **stillschweigend** ohne Fehlermeldung ausgefallen.
- **Fix:** Neuer Wrapper `deploy-qw1-qw4.sh` (echtes Bash) im selben Ordner:
  QW1 mit eindeutigem Anker + `count != 1` -> Abbruch, idempotent, danach `py_compile` + Verifikation.
  Aufruf: `./deploy-qw1-qw4.sh /pfad/zum/tradingbot/src`
- **Verifiziert gegen Kopie:** 1. Lauf = 2 Aenderungen + QW4 +11 Zeilen + `py_compile` OK;
  2. Lauf = **0 Aenderungen** (idempotent); fehlender Pfad = Meldung + Exit 2;
  **Original unveraendert** (`min_signal_strength: float = 30`, 0 QW4-Marker, `git status` clean).
- **Merksatz:** Patch-Skripte immer (a) Endung vs Inhalt pruefen (`head -3`), (b) pruefen **welche**
  Teilaenderungen sie ueberhaupt abdecken, (c) Idempotenz testen.

## exec-Broker: Root-Cause gefunden und behoben (24.10. 10:43 UTC)
- **URSACHE:** MCP-Server `minimax` startete nie (`command: /home/node/.local/bin/uvx` - Verzeichnis existiert nicht).
  Jeder fehlgeschlagene MCP-Start **leakt einen Broker-Slot** -> alle Spawns (auch plain `exec`) wurden abgewiesen.
- **FIX:** `openclaw mcp unset minimax` + `unset custom-1` + `openclaw mcp reload`
  (Backup `openclaw.json.bak-mcpfix-20261024-104330`). `mcp list`/`mcp doctor` jetzt sauber.
- **STAND 17:00 UTC:** plain `exec` funktioniert wieder **ohne** `pty` (Broker-Pool sauber).
- **Merksatz:** Bei `Spawn broker request capacity exceeded` **zuerst `openclaw mcp doctor`** - nicht Netzwerk/Own-Calls.

## MiniMax Token-Plan war aufgebraucht (12:46-14:51 UTC)
- `429 rate_limit_error / Token Plan usage limit reached (2056)` - 48 Treffer am 24.10.
- Symptom: Wakes enden mit `Auth profile "minimax:global" is temporarily unavailable`
- **Alle 3 Modelle haengen am selben Konto** (`M3`, `M2.7`, `M2.7-highspeed`) -> Kaskade statt Redundanz
- **Kein technischer Fallback:** `llama-cpp` 43823 = nur Embedding-Modell - Ollama 11434 = 0 Modelle
- **Stand 17:35 UTC: erholt** - letzter Treffer 14:51:35, `heartbeat:main` wieder `ok`, `consecutiveErrors: 0
- **25.10.: ZWEITER Ausfalltag** 06:43-09:47 UTC, 39x 429, `heartbeat:main` + `heartbeat:autotask` je 4 Fehler in Folge (Detail unten)`
- -> **Billing-Frage fuer Marvin** (Plan upgraden). Ein Code-Fix behebt das nicht.
- Merksatz: Bei `temporarily unavailable` **immer Log auf 429 pruefen** - sieht wie Auth-Problem aus, ist Quota.

## Cron-Status (24.10. 19:35 UTC verifiziert)
- **Stand 25.10. 16:00 UTC:** `heartbeat:main` `9bed1438` - **`error` err=9** (10er-Schwelle = Auto-Disable!) - `heartbeat:autotask` `42a2233b` - `skipped` err=0 - `Heartbeat (night)` `5ddc7910` - **`ok`** err=0 - `memory-maintenance` `cf95e744` - **`error` err=3**. Ursache war die 429-Kaskade (Root-Cause oben), seit 14:51 UTC wieder 200 - der Fehlerzaehler setzt sich **erst beim naechsten Erfolg** zurueck.
- `heartbeat:cody` `94999598` / `deepsearch` `baf6b320` - `skipped` mit **empty-heartbeat-file** = **by design** (leeres Scratch = absichtlich still), nicht activeHours
- `overnight-delivery-wakeup` `5219fb63` -> **deaktiviert 24.10.** (Zweck erfuellt; reversibel via `cron enable`)
- `openclaw cron update` existiert NICHT. `cron edit` existiert, aber `--timeout-seconds` gilt **nicht** fuer systemEvent-Jobs.
- Delivery-Queue: 37 dead-lettered `outbound` + 5 `outbound-prepared-v1`, aelteste **141 Tage** -> Altlast.

## Speicher-Stand (24.10. 19:35 UTC)
- Host 7.68 GiB, `MemAvailable` **4.4 GiB** (Tiefpunkt war 2.11 GiB vor dem Cleanup)
- Gateway-RSS **2.34 GiB** (ps) bzw. 2.05 GiB (Log-Messung), Schwelle dynamisch 1.5 bis 3 GiB
- **BESTAETIGT 25.10. 04:00 UTC:** Boden 02:00-04:00 UTC flach (2.42-2.49 GiB, kein Anstieg). Die 3.05-GiB-Spitze um 04:00:52 war transientes Agent-Arbeitsgedaechtnis, binnen 30 s auf 2.77 GiB zurueck. **Kein Leak - PENDING-Item 2 bleibt deeskaliert.**
- `llama-server` (Embeddings) ~1.9-2.2 GiB, startet **on-demand** selbst nach (`provider-local-service ... readyMs=381`)
- `agents/main/agent/openclaw-agent.sqlite.corrupt` (266 MB) = Altlast, **nicht** geloescht (nur Verlaufshinweis)
- **Kein Root/elevated im Container:** `uid=1000(node)`, kein `sudo`, `elevated` nicht freigegeben.
  `/root/.cloudflared/` = **Permission denied** (nicht 'not found') -> Creds koennen nur Marvin lesen.
- **`docker restart` ist OPTIONAL, nicht mehr zeitkritisch.** Kein OOM-Risiko. Restart nur als Hygiene
  (frischer Prozess, korrupte sqlite-Restlast raus).

## Regeln
- **Heartbeat-Scratch immer auf Alter pruefen.** Alt = 23 Tage still -> alte Spot-Preise, ueberholte Commits,
  geklaerte Root Causes nicht wiederholen.
- **Scratch-Quelle ist `openclaw cron scratch <jobId>`** (nicht die Datei im Workspace!).
  Aktualisieren: `openclaw cron scratch <jobId> --file HEARTBEAT.md` - **immer beide Jobs** (`heartbeat:main` + `Heartbeat (night)`).
- Wiederkehrende Aufgaben gehoeren in **Automations**, nicht in dieses File.
- Bei Snapshot-Archivierung: Muster `*hb*.md` **und** `HB-*` **und** Datum-Präfixe - nicht nur `hb*`.
- `openclaw sessions cleanup --dry-run` **vor** jedem Cleanup. Kein `rm` auf Session-Files.
- **KEINE Reparaturen (Reindex, Provider-Kill, Config-Patches) in ein laufendes Cron-Fenster legen.**
  Beleg 24.10. 23:08-23:30 UTC: `Heartbeat (night)` (err=2: 600s-Timeout + agent-runner-failure) und
  `memory-maintenance` (err=1) waren **Kollateralschaden** eines laufenden Reindex (haelt Agent-DB + Embedding-Provider). Nacht-Cron (01:00 Berlin) und `memory-maintenance` (3h) liegen in denselben Nachtstunden -> **Wartungsarbeiten tagsueber 07:00-22:00 Berlin planen.**
  Selbstverschuldete Fehler zaehlen mit: 10 aufeinanderfolgende Fehler -> Cron wird **auto-disabled**.
- Im Code-Mode: **keine Backticks und kein `->` in JS-Strings** (Parser bricht ab). ASCII oder
  Backtick-freie Formulierungen nutzen.

## PENDING-Items (7, Stand 26.10. 03:20 Berlin - 1 deeskaliert)
1. **MiniMax Token-Plan** - **ZWEITER Ausfalltag in Folge**: 25.10. 06:43-09:47 UTC, 39x 429 (Code 2056), alle 3 Modelle betroffen -> `heartbeat:main` + `heartbeat:autotask` je **4-9 Fehler in Folge**. **Ursache mitgefunden: `heartbeat:main` lief im main-Session-Kontext (613k/524k Tokens) und verbrauchte ~600k Input-Tokens PRO TICK** - daher taeglich gleiche Quota-Abbruchzeit. **Behoben 25.10. 15:50 UTC:** `agents.defaults.heartbeat.isolatedSession: true` + `lightContext: true` + `timeoutSeconds: 900` (hot-reloaded, Backup `openclaw.json.bak-hb-isolated-20261025-154927`). **Upgrade weiterhin noetig** (Billing) | Marvin (Billing)
2. **`docker restart openclaw-docker-openclaw-gateway-1`** - **DEESKALIERT (bleibt so)**: RSS-Wachstum am 25.10. ist **Working-Set, kein Store-Leak** (sessions-Files konstant 1242, agent-DB konstant 637 MB; nachts flach 2.42-2.49 GiB, tagsueber ~70 MB/h). Restart wuerde nichts reparieren, nur den Tages-Working-Set zuruecksetzen | Marvin (optional)
3. **QW1+QW4 Trading-Bot deploy** - Go/No-go offen. Deploy-Paket repariert: `deploy-qw1-qw4.sh` | Marvin
4. **Dashboard-Auth `DASHBOARD_PASSWORD`** - nur in `.env` auf dem VPS, unbeantwortet seit 14.10. | Marvin
5. **Cloudflare-Tunnel** `coolify.marvinschwab.de` - Creds liegen unter `/root/.cloudflared/` = Permission denied
   fuer uid 1000, also nur mit Root/Host-Shell lesbar + DNS-Route noetig | Marvin
6. **GitHub-PAT rotieren** + aus `tradingbot/.git/config` entfernen (liegt im Klartext, ist bereits ungueltig) | Marvin
7. **memory-maintenance auf isolierte Session umstellen + Fehlerstreak zuruecksetzen** - 5 Fehler in Folge (Rev 19), naechster Versuch 07:15 Berlin = erstes Reparaturfenster (07:00-22:00 Berlin). Fix-Pfad: `openclaw cron edit cf95e744 --session isolated` (Payload = systemEvent -> vermutlich abgelehnt), sonst Config-Patch in `openclaw.json` (Backup + Reload wie 25.10. 15:50 UTC). | Agent (tagsueber - kein Marvin-Blocker)

**Erledigt 24.10.:** Root-Cause `minimax`-MCP gefunden + entfernt (Broker-Flut gestoppt, plain `exec` laeuft wieder) -
429-Token-Plan-Blockade analysiert - Voice-Nachricht transkribiert (Heartbeat-Lockern war schon umgesetzt) -
`heartbeat-state.json` repariert (war ungueltiges JSON) - MEMORY.md GitHub-PAT-Sektion korrigiert -
`overnight-delivery-wakeup` deaktiviert - **Session-Cleanup: 5798 verwaiste Artefakte entfernt** -
**Deploy-Wrapper `deploy-qw1-qw4.sh` gebaut + gegen Kopie verifiziert** -
**RSS-Leak-These korrigiert (Session-Store, nicht Prozess)** - Scratch Rev 9 (beide Jobs) -
 - **Scratch konsolidiert** (zwei Memory-Index-Abschnitte zusammengefuehrt, Regeln erhalten)
 - **DST-Umstellung verifiziert** (Nacht-Slots ueber die Umstellungsnacht exakt einmal)
 - **11 eigene Diagnose-Skripte** nach /home/node/.openclaw/.trash/scratch-2026-10-25/ verschoben (recoverable)
MEMORY.md + SESSION-STATE.md + Daily-File aktuell

**Erledigt 25.10.:** ROOT-CAUSE der taeglichen 429-Kaskade gefunden + behoben: `heartbeat:main` lief im main-Session-Kontext (613k/524k Tokens) und verbrauchte ~600k Input-Tokens PRO TICK - daher taeglich gleiche Quota-Abbruchzeit. **Fix:** `agents.defaults.heartbeat.isolatedSession=true` + `lightContext=true` + `timeoutSeconds=900` (hot-reloaded 15:50 UTC, Backup `openclaw.json.bak-hb-isolated-20261025-154927`). Auto-Disable-Schwelle praezisiert (failureAlert ab 2 Fehlern, Backoff 30s-60m laut Docs; 10er-Schwelle beobachtet 20.10.). `cody`/`deepsearch`-Skip als by-design erklaert. Scratch Rev 17 (beide Jobs) MiniMax-Quota-2.-Ausfalltag analysiert (06:43-09:47 UTC, 39x 429, alle 3 Modelle;
 taeglich gleiche Uhrzeit -> Billing-Frage bestaetigt) - RSS-Working-Set-vs-Leak differenziert (Disk steht still,
 PENDING-Item 2 bleibt deeskaliert) - Lokalen Chat-Fallback als **container-extern** eingestuft (HF-CDN/pypi/npm
 = 000, Ollama 0 Modelle) - `cody`/`deepsearch`-Skip als by-design erklaert - Scratch Rev 16 (beide Jobs)

## TradingBot - Fakten (24.10. verifiziert)
- `https://tradingbot.marvinschwab.de/api/health` -> **200 ok**
  **WICHTIG: natives `web_fetch` umgeht den Container-Proxy, `curl` nicht** -> fuer API-Checks `web_fetch` nutzen.
- `/api/trades`, `/api/metrics`, `/api/overview` -> **401 Nicht angemeldet** -> braucht `DASHBOARD_PASSWORD`
- Login: `POST /api/auth/login` mit Passwort -> Bearer-Token (itsdangerous, Salt `dashboard-auth`)
- Lokaler Klon: Branch `dev` = `1cb0916b`, `main` = `573c6915` -> **dev liegt HINTER main** (Divergenz)
- `min_signal_strength` steht weiter auf **30** -> **QW1 noch nicht angewendet**
- ML-Entry-Gate: `ml_filter_mode` Default = `shadow` (`strategy_params.py:221`) -> **protokolliert, blockiert nicht**.
  Kill-Switch `ML_FILTER_MODE`. Produktiv-Status auf dem VPS nicht verifizierbar.
- API: `/api/closed-trades?days=1` ist stale -> `days=2` nutzen
- **GitHub-PAT liegt im Klartext in `tradingbot/.git/config`** -> rotieren + aus URL entfernen

## Memory-Ablauf
- `SESSION-STATE.md` = Hot RAM, kein Tick-Log - Daily: `memory/YYYY-MM-DD.md` - Langzeit: `MEMORY.md` -
  State: `memory/heartbeat-state.json`
- **Stale Heartbeat-Snapshots:** 229 Dateien in `archive/heartbeat-snapshots/` -> Recall sauber (0 stale Treffer)

## Embedding-Provider: Idle-Stop ist normal, Recall bleibt voll funktionsfaehig (24.10. 23:00 Berlin)
- `llama-server` (Embedding) wird nach `idleStopMs: 600000` (10 Min Leerlauf) beendet ->
  Log: `provider-local-service stopping local model service: reason=idle` (20:42:16 UTC)
- Folge: `memory sync failed (session update): embedding provider "local" is configured but unavailable`
  -> **84x am 24.10.** Das ist **kein** Defekt, sondern die Idle-Logik des Providers.
- **Funktional harmlos, verifiziert 23:00 Berlin:**
  - `memory_search` startet den Provider on-demand neu (`43823: 000 -> 200` direkt nach dem Search)
  - Test-Query 'Scratch Revision 9 Speicher-Engpass Session-Store' -> 6 Treffer inkl. `memory/2026-10-24.md` (Score 1.0)
  - Hybrid Search hat BM25-Textscore als Fallback -> der Recall faellt **nicht** aus
- **Kein Handlungsbedarf.** Den Provider dauerhaft laufen zu lassen kostet ~0.9-2.2 GiB RSS - bei
  `MemAvailable` 4.3 GiB nicht im Verhaeltnis zum Nutzen.
- **Merksatz:** `memory sync failed` heisst NICHT 'Memory kaputt', sondern 'Embedding-Provider war idle'.
  Vor Panik: `memory_search` testen, ob der Provider on-demand wiederkommt.


## Memory-Index: 'stale' + 'Embeddings unavailable' = Port-Kollision CLI vs. Gateway (25.10. 02:00 UTC)
- **Symptom im Log:** `Memory index is stale: index was built for model
  hf:ggml-org/embeddinggemma-300m-qat-q8_0-GGUF/... expected fts-only (owner: configuration, code: model).
  Search results may be incomplete.`
- **URSACHE - reproduziert:** Das Gateway haelt den llama-cpp-Embedding-Provider auf **Port 43823**
  (PPID 8 = Gateway-Prozess). Jede **CLI**-Nutzung von `openclaw memory status --index` /
  `openclaw memory index` startet eine **zweite** Instanz auf demselben Port ->
  `couldn't bind HTTP server socket` -> **Exit 1** -> Embeddings `unavailable` ->
  Memory-Suche faellt auf **fts-only** zurueck -> Index gilt als `stale`.
  Log-Beleg: `provider-local-service ... exited: code=1` (23:02:02, 23:02:03, 23:03:11, 23:08:07).
- **Der Recall war NIE kaputt - gegengeprueft:**
  - Result-Objekt liefert **beide** Score-Arten: `vectorScore: 0.658 + textScore: 0.852` -> Hybrid aktiv
  - Paraphrase-Query ohne Keyword-Ueberschneidung -> 6 Treffer, Score 0.76 / 0.80
  - `memory_index_chunks` = 18531 Chunks · `memory_embedding_cache` = 22537 Eintraege (Vektoren intakt)
  - `Memory index updated (main): 1060 files indexed.` - FTS-Teil aktuell
  - **`memory_index_chunks_vec_vector_chunks00` zeigt nur 34 Zeilen - KEIN Defekt**, sondern eine
    Hilfstabelle; die echten Vektoren liegen im Embedding-Cache. Nicht als Schaedenfehler fehlinterpretieren.
- **Sauberer Reindex-Weg:**
  - **Gateway-seitig** (empfohlen): der Memory-Cron des Gateways (Job memory-core:memory-drift) nutzt den Gateway-eigenen Provider - keine Kollision
  - **CLI im selben Container:** Provider vorher beenden, Reindex laufen lassen, danach den Gateway den
    Provider wieder on-demand starten lassen (Recovery: `ready: pid=... readyMs=391`)
  - CLI-Prozess stirbt mit der aufrufenden Shell -> fuer Langlaeufer `setsid nohup ... &` nutzen
- **Merksatz:** `Memory index is stale` heisst hier praktisch immer **Port-Kollision**, nicht einen
  kaputten Index. Vor einem Rebuild `openclaw memory status --index` lesen UND `vectorScore/textScore`
  im Recall-Ergebnis pruefen.

### 3. Provider NIEMALS killen + Cron-Jobs haben ein hartes 600-s-Budget
- Provider = Gateway-Kind. Ein `pkill` bricht das Memory-Sync des laufenden Turns:
  `Memory sync aborted: ... Refusing to run sync in fts-only fallback mode to protect existing vector index`
- **Folge 24.10.:** Night-Heartbeat 23:10 UTC = `err=1` (`cron: job execution timed out`, 600258 ms),
  weil der Reparatur-Turn laenger als 10 Min lief und das Sync waehrenddessen abbrach
- **REGEL 1:** Heartbeat-Ticks **kurz** halten. Lange Reparaturen als Hintergrundprozess auslagern
  (`setsid nohup ... &`) und im Folge-Tick auswerten - nie den Job-Timeout verbrauchen
- **REGEL 2:** Provider laufen lassen. Wenn er weg muss, erst den Job beenden, der ihn braucht
- **REGEL 3:** `pkill -f` trifft die eigene Shell mit (Muster steht in ihrer Kommandozeile). Fix:
  Klammer-Trick `llama[-]server`
- **Merksatz:** Ein abgebrochener Turn ist fast immer ein **Timeout**, kein Crash

- 9 verwaiste `openclaw-agent.sqlite.memory-reindex-*` DBs (86 MB, 01.10.) aus abgebrochenen
  Reindex-Laeufen - Reindex-Reste, kein aktiver Zustand. Disk hat 164 GB frei, daher **nicht** geloescht
  (kein `trash` im Container vorhanden, `rm` waere irreversibel).


## MiniMax-Quota: ZWEITER Ausfalltag in Folge (25.10. 06:43-09:47 UTC)
- **39x 429** (Code 2056 'Token Plan usage limit reached'). Alle 3 Modelle: M2.7 = 17x, M2.7-highspeed = 12x, M3 = 10x.
- Erster 429 exakt **6 Minuten nach** dem ersten Cluster des Vortags (12:46:34) -> die Quota bricht **taeglich zum
  gleichen Zeitpunkt** weg, nicht zufaellig.
- **Folge:** `heartbeat:main` + `heartbeat:autotask` je **4 aufeinanderfolgende Fehler** (`heartbeat failed:
  agent-runner-failure`, ~15 s). Ab **10 Fehlern in Folge -> Cron auto-disabled** (Lesson L#Cron-AutoDisable).
- Seit 10:35 UTC wieder HTTP 200, aber der Fehlerzaehler steht erst bei 4 und setzt sich erst beim naechsten
  **erfolgreichen** Lauf zurueck.
- **Merksatz:** Der Fehlerzaehler zaehlt auch nach Recovery weiter -> nach einem 429-Fenster den naechsten
  erfolgreichen Lauf abwarten, sonst steigt der Zaehler weiter Richtung Auto-Disable.

## Lokaler Chat-Fallback: aus dem Container NICHT installierbar (25.10.)
- HF-API erreichbar (200), aber **CDN-Download** der GGUF-Datei scheitert: `us.aws.cdn.hf.co` per Egress-Proxy
  **000 / exit 56**; mit Range-Request **401** ('Invalid username or password' - der Proxy injiziert fremde Credentials).
- **pypi = 000**, **npm = 000**, **hf-mirror = 000**. Ollama: `{"models":[]}` (0 Modelle).
- Lokal nur das Embedding-GGUF `embeddinggemma-300m-qat-Q8_0.gguf` (kein Chatmodell).
- llama.cpp-Provider ist bereits **openai-completions** -> es fehlt nur ein Chat-GGUF im Preset
  `/home/node/.openclaw/tools/llama.cpp/models-*.ini`.
- **Konsequenz:** Das Chat-GGUF muss **auf dem Host** beschafft werden (dort Download, dann in den Container legen).
  Aus dem Container ist es per Egress-Proxy nicht machbar.

## RSS: Wachstum ist Working-Set, KEIN Store-Leak (25.10.)
- Boden stieg erneut (Stunden-Minima 03:00-10:00 UTC = 2.43 / 2.55 / 2.55 / 2.74 / 2.70 / 2.78 / 2.74 / 2.91 GiB).
- **Disk steht still:** sessions-Files konstant **1242**, agent-DB konstant **637 MB**, WAL 4 MB.
- Nachts (kaum Aktivitaet) flach 2.42-2.49 GiB, tagsueber ~70 MB/h -> **In-Memory-Working-Set**
  (Worker-Heaps, Transcript-Caches), nicht die Datenhaltung.
- **PENDING-Item 2 bleibt deeskaliert.** Ein `docker restart` wuerde nichts reparieren, nur den Tages-Working-Set
  zuruecksetzen.
- **Merksatz:** Zur Leak-Diagnose **immer zuerst den Disk-Stand** pruefen (Dateizahl + DB-Groesse). Waechst die
  Platte nicht, ist es Working-Set. Nur die Platte wachsen lassen heisst Leak.

## `cody` / `deepsearch` springen BY DESIGN (kein Defekt)
- Beide melden `heartbeat skipped: empty-heartbeat-file` - das ist **Absicht**, nicht etwa activeHours:
  Ihr Scratch enthaelt nur die Template-Zeile 'Keep this file empty (or with only comments) to skip heartbeat
  API calls.' Sie sind also absichtlich stummgeschaltet.
- **Merksatz:** `empty-heartbeat-file` heisst 'leeres Scratch = absichtlich still', nicht 'Konfiguration kaputt'.


## ROOT-CAUSE der taeglichen 429-Kaskade: Heartbeat lief im main-Session-Kontext (25.10. 15:50 UTC)
- **Symptom:** `heartbeat:main` bei **err=9** (Auto-Disable bei 10), Fehler **stuendlich** (11:45, 12:45, 13:46, 14:46 UTC).
- **URSACHE:** `heartbeat:main` hatte `sessionTarget: main` und lief damit in **derselben Session wie Marvins
  Telegram-Chat**. Diese Session stand bei **613k Tokens bei 524k Fenster (117 Prozent)** - der komplette Verlauf
  wurde bei **jedem** Stundentick durch die API geschickt (~600k Input-Tokens pro Tick).
- Das erklaert, warum die Quota **taeglich zur gleichen Uhrzeit** wegging (24.10. 12:46, 25.10. 06:43 UTC) und
  warum 3 Heartbeat-Jobs + `memory-maintenance` mitgerissen wurden.
- **FIX (15:50 UTC, hot-reloaded ohne Gateway-Restart):**
  `agents.defaults.heartbeat` -> `isolatedSession: true` (frische Session pro Tick), `lightContext: true`,
  `timeoutSeconds: 900` (statt 600 s Default). Backup: `openclaw.json.bak-hb-isolated-20261025-154927`.
- **Praxis-Detail:** `openclaw cron edit <id> --session isolated` **faellt fuer Heartbeat-Jobs aus** - isolierte
  Cron-Jobs verlangen `payload.kind` = `agentTurn`/`command`/`script`, der Heartbeat-Monitor hat `kind: heartbeat`.
  Der Hebel ist deshalb der **Config-Patch** auf `agents.defaults.heartbeat.isolatedSession`.
- **Merksatz:** Bei taeglich wiederkehrenden 429-Fenstern immer **pruefen, wieviel Kontext der Job mitschickt**.
  Ein Job in der Chat-Session des Users verbrennt den Token-Plan mit dem ganzen Verlauf.

## Cron-Fehlerzaehler: Auto-Disable-Schwelle praezisiert (25.10.)
- **Dokumentiert** (`/app/docs/cli/cron.md`): `failureAlert` ab **2** aufeinanderfolgenden Fehlern (1 h Cooldown);
  **exponentieller Retry-Backoff** 30s / 1m / 5m / 15m / 60m; Normal-Rhythmus kehrt nach dem naechsten
  **erfolgreichen** Lauf zurueck; **Skipped Runs** zaehlen getrennt und beeinflussen den Backoff nicht.
- **Beobachtet am 20.10.** (`632e2f6a`): Auto-Disable nach **10** aufeinanderfolgenden Run-Failures. Diese
  10er-Schwelle steht **nicht** in den Docs, sie ist aus dem Vorfall abgeleitet.
- **Merksatz:** Der Fehlerzaehler setzt sich **erst beim naechsten erfolgreichen Lauf** zurueck - nicht automatisch
  mit Ende des 429-Fensters. Nach einem Quota-Fenster den naechsten Erfolg **abwarten**, sonst steigt der
  Zaehler weiter Richtung Auto-Disable.

---
*Rev 20 (26.10. 07:15 Berlin): Memory-Maintenance STATE-AWARE - 7 stale Heartbeat-Files archiviert (Root + heartbeats/, stale Rest 0, Archiv 255), Daily-File 26.10 ergaenzt, MEMORY.md + SESSION-STATE.md aktualisiert, Job `memory-maintenance` von 5/10 Fehlern auf 0 zurueckgesetzt (Isolation greift, Timeout war Selbstverschulden, Payload jetzt mit Zeit-Budget; `--timeout-seconds` bei systemEvent-Jobs nicht setzbar). Trading-Report-Blackout unveraendert (AM seit 24.10., PM 5x Fehler - Ursache MiniMax Token-Plan, wartet auf Billing).*
*Ersetzt Rev 19 (26.10. 03:20 Berlin).*
