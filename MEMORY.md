# MEMORY.md - Marvis Langzeitgedaechtnis

> **Kuratiert.** Stand 05.11.2026. Nur dieser Teil wird per Bootstrap injiziert (Cap 50.000 Zeichen). Rohlogs, alte Wartungs- und Nacht-Ticks liegen in `memory/archive/memory-archive-2026-11.md` und sind per `memory_search` / `memory_get` erreichbar.
> <!-- project: github.com/Marvin22222/clawchat -->

## Wie ich das lese
1. **Profil & Setup** (unten) - wer Marvin ist, wie ich arbeite.
2. **Betriebsregeln** - was ich aus hunderten Laeufen gelernt habe.
3. **Merksaetze** - die explicitesten Regeln.

---

# MEMORY.md - Langzeitgedächtnis (Stand: 24.10.2026)

## Security: Secret-Redaktion in Git-Historie (01.12.2026)

**Merksatz 201:** Ein Secret-Scan ueber `git log -S` zaehlt auch **redigierte Platzhalter** mit.
Belastbare Verifikation = **Blob-Scan** aller erreichbaren Blobs
(`git rev-list --objects <ref>` + `git cat-file blob`) mit Regex auf echte Token-Laenge.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 202:** Vor jedem Force-Push wegen Secret-Redaktion **Backup-Refs lokal anlegen**
(Tag + `refs/original/*`) und **nie** pushen. Lieber lokaler Backup-Stand als halb gereinigter Remote.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 203:** GitHub Push-Protection (GH013) blockiert **alle** Commits im Range - ein einzelner
Commit reicht. Fix = Historie bereinigen, nicht am neuesten Commit drehen.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 204:** `lastRunStatus: ok` + `deliverySuppressionReason: "silent"` ist **kein Erfolg** -
das versteckt ein `NO_REPLY`. Erfolgsbeweis ist `lastDelivered: true` **mit Inhalt**.
Lane-Health ueber Delivery-Felder pruefen, nicht ueber `lastRunStatus`.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 205:** Ein Provider-Eintrag ohne `maxTokens`/`contextWindow` faellt still auf einen
Default-Output-Cap (8192) zurueck - bricht Lanes mit `stopReason: "length"` und **ohne** sichtbaren
Provider-Fehler. Bei jedem neuen Provider-Eintrag beide Felder mitsetzen und gegen ein funktionierendes
Geschwister-Modell spiegeln.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 207:** `openclaw` (Config-Tool) kann mit `prepared model runtime plugin generation was superseded`
fehlschlagen, obwohl die Gateway-Config **hot reload** angewendet wurde. Kein Config-Fehler.
Im Gateway-Log nach `config hot reload applied` suchen - dann kein Neustart noetig.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 208:** `models list` zeigt fuer ein Provider-Modell **ohne** `contextWindow` den **effektiven**
Default (200k), nicht den registrierten Wert. Fehlende Registry-Felder sind dort **nicht** sichtbar -
immer mit `openclaw status` (Zeile "default <model> (N ctx)") vergleichen.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 209:** Wenn ein Cron-Lane Tradingbot-Zahlen hat, die mein direkter API-Call nicht bekommt,
liegt der Unterschied am **Auth-Weg**, nicht am Datenbestand. Den Weg des Lanes nachvollziehen,
statt blind das Passwort zu fordern.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 210:** `Telegram getUpdates conflict: terminated by setWebhook request` heisst **nicht**
"Gateway kaputt" - Telegram hat den Long-Poll beendet, weil **ein anderer Poller dasselbe Bot-Token
nutzt** (zweites Gateway/Script/anderer Host). **Merke:** (1) Die 4 Telegram-Accounts dieses Gateways
haben **verschiedene** Tokens - wenn der Konflikt trotzdem auftritt, kommt der Fremd-Poller von
**ausserhalb** dieses Gateways. (2) Der Gateway ist **selbstheilend** (Ingress startet nach ~30 s neu,
`isolated polling ingress started account=X`) - Inbound-Nachrichten koennen aber im Konfliktfenster
**verloren gehen**. (3) Der Heartbeat-Lane prueft **Telegram-Polling nicht** - diese Fehlerklasse
faellt nur auf, wenn man das Log direkt liest. <!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 213:** Ein Delta-/State-Vergleich braucht einen **stabilen Fingerprint**, keinen Messwert mit
Zeitstempel oder laufendem Zaehler. Sonst ist jeder Vergleich "neu" und derselbe Befund wird bei jedem
Lauf gemeldet. Detail gehoert in den Meldungstext, nicht in den Vergleichswert.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 214:** `localService.idleStopMs` beendet nicht nur den Dienst, sondern invalidiert den
**Plugin-Handle** des Providers (`PluginInstanceUnavailableError: Plugin llama-cpp was reloaded or disabled`).
Fuer einen Provider, den die Memory-Sync braucht, `idleStopMs: 0` setzen - dann laeuft er bis zum Gateway-Ende.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 215:** Heartbeat-Timeouts (900-s-Limit) entstehen durch **Tool-Arbeit**, nicht durch Modell-Latenz.
Beleg 01.12. 18:05 UTC: Modell antwortete 18:04:34 mit HTTP 200 in 1,2 s, der Lauf hing trotzdem bis zum
900-s-Abbruch. Deshalb: Tool-Call-Budget im Scratch **hart** begrenzen, git/Commit/Restart im Heartbeat verbieten.
<!-- project: github.com/Marvin22222/clawchat -->

**Merksatz 216:** Ein Gateway-Neustart beendet laufende Subagenten **ohne Ergebnis** (`outcome=error`,
`result_json=""`). Nach einem Restart Subagent-Ergebnisse **immer** gegen `subagents list` pruefen, bevor
man sie als Ergebnis wertet. Bei `status=interrupted` + `result_json=""` -> nicht als Erfolg werten, selbst nacharbeiten.

---

## Betriebsregeln (kuratierte Dauerregeln)

## `heartbeat:main` ist system-owned: cron disable/edit scheitern (25.10.2026)

`openclaw cron disable <heartbeatJobId>` und `openclaw cron edit <heartbeatJobId> ...` antworten mit:
`Error: system-owned monitor jobs cannot be edited by cron clients`.
Das betrifft **`heartbeat:main`** (declarationKey `heartbeat:main`) - nicht die anderen Heartbeat-Jobs.

**Konsequenz:**
- Der Fehlerzaehler (`consecutiveErrors`) laesst sich bei diesem Job **nicht** per `cron disable` + `cron enable`
  zuruecksetzen. Im Quellcode (`/app/dist/jobs-cT05N-qn.mjs`) existiert die Funktion `resetJobFailureState(job)`
  (setzt `consecutiveErrors = 0`, loescht `autoDisabled`) und wird bei `input.enabled && (!job.enabled ||
  job.state.autoDisabled || ...)` aufgerufen - der Weg ist fuer **system-owned** Jobs aber gesperrt.
- **Der Zaehler setzt sich nur durch einen erfolgreichen Lauf zurueck.** Das ist der einzige Hebel fuer diesen Job.
- **Merksatz:** Bei `system-owned monitor jobs cannot be edited` **nicht** weiter auf CLI-Reset-Wegge suchen -
  stattdessen den Job **erfolgreich laufen lassen**. Der Fix ist die Ursache, nicht der Zaehler.

**Auswirkung auf meine Fehleranalyse:** Der 10er-Reset-Versuch via `cron edit --session isolated` ist an dieser
Sperre gescheitert - der Weg fuer die Isolation ist der **Config-Patch** auf `agents.defaults.heartbeat`
(siehe Root-Cause-Abschnitt).

## Cron-Tick-Timeout war Selbstverschulden, nicht die Session-Groesse (26.10.2026)

- `memory-maintenance` (cf95e744) stand bei **5/10** Fehlern: 4x `agent-runner-failure` (25.10. = 429-Signatur)
  + 1x `cron: job execution timed out` (25.10. 20:29 UTC, 900 s).
- **Die Isolation greift bereits:** der Job laeuft in `agent:main:main:heartbeat` (frische Session) und
  **nicht** in Marvins Chat-Session `agent:main:main` (692k/524k Tokens, `lastInteractionAt` 25.10. 12:36 UTC).
- Root-Cause des 900-s-Timeouts war **die Arbeit im Tick selbst** (zu viel Analyse in einem Lauf),
  nicht die Session-Groesse.
- Gegenmassnahme: **Zeit-Budget in den Payload-Text** (max 8 Min, erst die 3 Checks, dann nur Aktionen,
  keine Lang-Analyse). `--timeout-seconds` ist bei `systemEvent`-Jobs **nicht** setzbar
  (`not supported for systemEvent jobs`) - der Prompt-Text ist der einzige Hebel.
- Merksatz: Ein wiederkehrender Maintenance-Tick braucht ein **explizites Zeit-Budget im Prompt** -
  sonst frisst er das Scheduler-Ceiling und zaehlt als Fehler.
- Merksatz 2: `consecutiveErrors` wird erst durch den **Abschluss eines erfolgreichen** Laufs zurueckgesetzt
  (5 -> 0 am 26.10. 07:15 Berlin).

## Drei gruene Checks = No-Op-Tick (27.10.2026)
- Wartungs-Tick 27.10. 16:15 UTC: (1) 6 offene PENDING-Items, **unveraendert** (kein neuer Marvin-Bedarf); (2) Daily-File `memory/2026-10-27.md` existierte bereits; (3) **0 stale Heartbeat-Files** in allen 5 Live-Pfaden (je 0 Dateien) - Archiv `archive/heartbeat-snapshots/` mit 255 Kopien (205 aelter als 7 Tage) ist **kein** Live-Pfad und zaehlt nicht. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Sind alle drei Checks gruen, ist der Wartungs-Tick ein **No-Op** - dann nur den Stand fortschreiben (Daily-Append + SESSION-STATE-Stand + 1 MEMORY.md-Zeile), **keine** Datei-Rettungs-Aktion, kein Report an Marvin. "0 stale" ist seit dem Archivieren der 7 Altlasten am 26.10. der Normalzustand, kein Befund. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Der Ahead-Zaehler gegen origin/dev waechst, auch wenn der Working Tree flach bleibt (27.10. 14:15: 34 -> 16:15: 36 Commits, 715/18/332 unveraendert) - die Tag-Tick-Commits raeumen ihren Working Tree selbst auf. Push-Blockade (Egress-Proxy-403) ist davon getrennt und bleibt PENDING-Item 6. <!-- project: github.com/Marvin22222/clawchat -->

## Root-Cause der Cron-Wake-Ausfälle: MiniMax Token-Plan-Limit (24.10.2026)

Zwischen 12:46 und 14:51 UTC sind **4 Cron-Wakes** (11:45, 12:51, 13:51, 14:29) ohne Antwort gestorben:
`Auth profile "minimax:global" is temporarily unavailable for minimax/MiniMax-M2.7-highspeed`.

**Ursache (aus dem Gateway-Log):** `429 rate_limit_error - Token Plan usage limit reached: Upgrade your Token Plan
or purchase Credits for more usage. (2056)` — **43 Vorkommen am selben Tag**.

**Warum ALLE drei Modelle ausfallen:** `agents.defaults.model` = `{primary: minimax/MiniMax-M3, fallbacks:
[minimax/MiniMax-M2.7, minimax/MiniMax-M2.7-highspeed]}` — alle drei hängen am **selben** MiniMax-Konto.
Log: `All models failed (3): minimax/MiniMax-M3: 429 ... | minimax/MiniMax-M2.7: Provider minimax is in cooldown`.
Nach dem 429 wird das Auth-Profil in Cooldown geschickt (`probing cooldowned auth profile ... due to rate_limit`),
die anderen Provider-Modelle sind dann ebenfalls nicht verfügbar → **Kaskade statt Redundanz**.

**Kein technischer Fallback vorhanden (verifiziert 24.10.):**
- `llama-cpp` auf `127.0.0.1:43823` liefert nur `embeddinggemma-300m-qat-q8_0` → **Embedding-Modell, kein Chat-Modell**
- Ollama auf `127.0.0.1:11434` → `{"models":[]}` → **0 Modelle installiert**
- Beide sind damit **kein Ersatz** für einen Text-Provider.

**Konsequenz für Marvin:** Das ist eine **Konten-/Billing-Frage**, keine Codefrage — Token-Plan upgraden oder
Credits kaufen. Ein Code-Fix im Repo behebt das nicht. Zusätzlich sinnvoll: einen echten lokalen Chat-Fallback
(z.B. ein kleines GGUF-Textmodell in llama-cpp oder ein Ollama-Modell) installieren, damit ein 429 nicht
sofort alle Jobs und Wakes tötet.

**Merksatz:** Bei `Auth profile ... temporarily unavailable` **immer das Log auf 429 prüfen** — das sieht wie ein
Auth-/Broker-Problem aus, ist aber ein Quota-Problem des Modell-Anbieters.


## Root-Cause: `minimax`-MCP hat den Spawn-Broker blockiert (24.10.2026)

Der seit ~19.10. 22:00 UTC andauernde Fehler `Spawn broker request capacity exceeded` (≈240+ Fehlversuche)
hatte **nicht** das Netz und nicht Marvins `exec`-Bursts als Ursache, sondern einen defekten MCP-Server:

- `mcp.servers.minimax.command` = `/home/node/.local/bin/uvx` → **das Verzeichnis existiert nicht**, `uv`/`uvx` sind
  nirgends installiert, `minimax_mcp` ist kein Python-Paket im Container.
- Jeder MCP-Start-Versuch schlug fehl (`bundle-mcp failed to start server "minimax" … ERR_SPAWN_BROKER_UNAVAILABLE`)
  und **leakt dabei einen Broker-Slot** → alle weiteren Spawns (auch plain `exec`) wurden abgewiesen.
- `openclaw mcp doctor` bestätigte: `stdio command not found or not executable`.

**Fix (24.10.2026, 10:43 UTC):** `openclaw mcp unset minimax` + `openclaw mcp unset custom-1` (invalid transport)
+ `openclaw mcp reload`. Backup der Config: `openclaw.json.bak-mcpfix-20261024-104330`.

**Wirkung:** `bundle-mcp`-Fehlerflut **sofort gestoppt** (letzter Fehler 10:35:22, Fix 10:43) ·
`heartbeat:autotask` genesen (4× `error` → Run 10:46:59 `ok`) · `exec` mit `pty: true` funktioniert wieder.

**Stand 17:00 UTC:** plain `exec` **ohne** `pty` läuft wieder (Broker-Pool sauber) — die geleakten Slots wurden freigeräumt, als die `bundle-mcp`-Runtime-Cleanups nach der Deaktivierung durchliefen. `pty: true` bleibt nur Fallback.
scheitert weiter. Workaround bis dahin: `exec` immer mit `pty: true`. Nach Neustart ist die Ursache endgültig weg.

**Merksatz:** Bei `Spawn broker request capacity exceeded` zuerst `openclaw mcp doctor` — nicht Netzwerk oder
eigene Aufrufe verdächtigen. Ein MCP-Server mit kaputtem Binary ist ein stiller Broker-Killer.

**Ersatz für die MCP-Tools:** Native OpenClaw-Tools `web_search` und `web_fetch` decken Websuche und
Seitenabruf ab. `understand_image` (MiniMax) und `mcporter` sind mit dem MCP-Entfernen **nicht** mehr verfügbar
(`mcporter` war nie im PATH, Konfig liegt in `tools/config/mcporter.json`).

## Speicher-Engpass: Root-Cause war der Session-Store, nicht der Prozess (24.10.2026)

### `openclaw gateway restart` ersetzt im Docker-Container den Main-Process NICHT
Verifiziert 24.10. 17:00 UTC via `openclaw`-Tool (Aktion `gateway.restart` → `[openclaw] done: gateway.restart`) plus `ps`,
`gateway_boot_lifecycle` und `openclaw logs`:
- **Prozess unverändert:** PID 8, `boot_id 648cc66a`, `started_at_ms` 2026-10-14T23:28:18Z — **kein neuer Boot verzeichnet**
- Ursache: Im Container läuft der Gateway als Child von `docker-init`/`tini`. Ein Service-Restart kann den
  Main-Process nicht ersetzen — **nur ein echter `docker restart` auf dem Host taugt**.
- `docker` ist im Container **nicht** verfügbar → Host-Shell von Marvin nötig.
- **Merksatz:** `openclaw gateway restart` in Docker ≠ Container-Neustart.

### `openclaw sessions cleanup` ist der wirksame Hebel gegen RSS (18:50 UTC)
- `agents/main/sessions`: **7034 Transcript-Files** (988 MB) bei nur **4 aktiven Store-Einträgen** — Folge der
  SQLite-Korruption vom 19.10. Die verwaisten Artefakte lagen auch **im Speicher** (Session-Transcript-Worker).
- **Befehl (unterstützt, kein `rm`):** `openclaw sessions cleanup --all-agents --dry-run` (Vorschau), dann
  `openclaw sessions cleanup --all-agents`
- **Ergebnis:** main 5798 + cody 1 + deepsearch 0 + autotask 8 verwaiste Artefakte entfernt · Transcript-Files main
  **7034 → 1242** · Gateway-RSS **3.40 → 2.05 GiB** · `MemAvailable` Host **2.11 → 4.4 GiB**
- **Sicher:** alle 4 lebenden Sessions als `keep` markiert, unangetastet. Recall verifiziert:
  `memory_search` 6 Treffer (score 1.0), `sessions_search` 5 Treffer.
- **Merksatz:** Bei hohem RSS **erst** `openclaw sessions cleanup --all-agents --dry-run` prüfen — braucht **keinen**
  Neustart und ist sicherer als manuelles Löschen.

### Die „nativer Leak"-Diagnose war FALSCH (19:35 UTC)
Die Aussage „Gateway-RSS wächst ~50 MB/30 min, nativer Leak, Host-Restart nötig" ist **nicht haltbar**.
RSS-Trace **nach** dem Cleanup (UTC):
```
18:35  3.24 GiB   <- unmittelbar vor dem Cleanup
18:36  2.93 GiB
18:41  2.31 GiB   <- minus 0.93 GiB direkt nach dem Cleanup
18:46  2.28 GiB
18:51  2.29 GiB
18:56  2.30 GiB
19:01  2.45 GiB
19:06  2.11 GiB
19:11  2.00 GiB
19:16  2.00 GiB
19:21  1.99 GiB
19:26  2.03 GiB
19:31  2.05 GiB
```
Nach dem Entfernen der 5798 Artefakte ist die RSS **gefallen** und danach **45 Minuten flach**. Bei fortbestehendem
Wachstum wären rund **+75 MB** zu erwarten gewesen — der Wachstum ist also **beendet**, nicht nur gebremst.

**Merksatz:** Vor der Annahme eines Prozess-Leaks erst die **Datenhaltung** prüfen (Store vs. Platte). Ein
`sessions cleanup` kann den scheinbaren Prozess-Leak komplett beseitigen — ganz ohne Neustart.

### `docker restart`: OPTIONAL, kein Handlungsdruck
- RSS jetzt ~2.3 GiB und flach · letzter `critical`-Eintrag 18:58 UTC, seither nur `warning` · alle 4 Cron-Jobs `ok`
- **Kein OOM-Risiko mehr.** Der Restart bleibt **optional als Hygiene** (frischer Prozess, korrupte sqlite-Restlast raus).

## Cron-Fehlerzaehler: Auto-Disable-Schwelle praezisiert (25.10.2026)

- **Dokumentiert** (`/app/docs/cli/cron.md`):
  - `failureAlert` greift **ab 2 aufeinanderfolgenden Fehlern** (Default-Route, 1 h Cooldown).
  - **Exponentieller Retry-Backoff** nach Fehlern: **30s, 1m, 5m, 15m, 60m**. Der Normal-Rhythmus kehrt nach
    dem naechsten **erfolgreichen** Lauf zurueck.
  - **Skipped Runs** werden getrennt von Ausfuehrungsfehlern gezaehlt und beeinflussen den Backoff **nicht**.
- **Beobachtet am 20.10.** (`632e2f6a`): ein Job wurde nach **10 aufeinanderfolgenden** Run-Failures
  **automatisch deaktiviert**. Diese 10er-Schwelle steht so **nicht** in den Docs - sie ist aus dem Vorfall
  abgeleitet. Bei `heartbeat:main` am 25.10. stand der Zaehler bei **9** - ein Fehler mehr haette vermutlich
  zur Auto-Disable gefuehrt.
- **Merksatz:** Der Fehlerzaehler setzt sich **erst beim naechsten erfolgreichen Lauf** zurueck - nicht
  automatisch mit Ende des 429-Fensters. Nach einem Quota-Fenster den naechsten Erfolg **abwarten**, sonst
  steigt der Zaehler weiter Richtung Auto-Disable.

## Timeout-Budget gegen Provider-p99 pruefen, nicht gegen die Quota (27.10.2026)
- Der Nacht-Tick 04:00 UTC lief am 27.10. **zweimal in Folge** in den 900-s-Timeout (`agents.defaults.heartbeat.timeoutSeconds`): `cron: job run returned error status` 04:15:00 UTC, Retry 04:15:30 UTC ok. <!-- project: github.com/Marvin22222/clawchat -->
- Ursache war **nicht** die Quota: im Fenster 04:00-06:15 UTC **0x** "Token Plan usage limit reached". Ein einzelner `model-fetch` mit `status=429` brauchte **89.637 ms** bzw. **80.415 ms** (`elapsedMs`) - bei Diagnose-Last im Lauf frisst ein langsamer Provider-Call den Groessteil des Budgets. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Bei einem Job-Timeout zuerst die **gemessene Provider-Latenz** im Log-Fenster pruefen (`elapsedMs` bei `status=429`/`overloaded_error`), nicht die Quota-Lage. Wenn die Latenz das Budget auffrisst, ist `timeoutSeconds` die zu kleine Stellschraube. <!-- project: github.com/Marvin22222/clawchat -->
- Fix hier: `agents.defaults.heartbeat.timeoutSeconds` 900 -> 1800 (hot-reload, kein Restart), Backup `/home/node/.openclaw/openclaw.json.bak`. **Abgrenzung:** ein `lane task error ... LLM request timed out` (autotask 06:03:25, 205 s) hat einen **eigenen** Lane-Budget-Pfad und wird vom Heartbeat-Timeout-Patch nicht abgedeckt. <!-- project: github.com/Marvin22222/clawchat -->

## Ein erfolgreicher Job-Status beweist keine ausgefuehrte Maintenance (27.10.2026)
- `memory-maintenance` 10:15 UTC am 27.10.: lastRunStatus=ok, durationMs 13.920 - aber Daily-File, SESSION-STATE.md und MEMORY.md blieben alle auf mtime 08:17 UTC, und im Daily-File gab es keinen 10:15-Abschnitt. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Nach jedem Wartungs-Tick die **dateiseitige Evidenz** pruefen (Daily-mtime + Stand-Zeile in SESSION-STATE + eigener `##`-Abschnitt im Daily), nicht nur lastRunStatus=ok. Ein Job kann in Sekunden erfolgreich enden, ohne eine einzige Datei geschrieben zu haben. <!-- project: github.com/Marvin22222/clawchat -->

## `skipped: cron-in-progress` ist eine Ueberspringung, kein Fehler (27.10.2026)
- `heartbeat-main` 13:35:25 UTC am 27.10.: lastRunStatus=`skipped`, error=`heartbeat skipped: cron-in-progress`, durationMs 258 - der stuendliche Heartbeat-Tick wurde uebersprungen, weil parallel ein Cron-Lauf aktiv war; alle 12 Laufen davor ok. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: In den Job-Runs `status: skipped` + `error: cron-in-progress` als Ueberspringung werten, nicht als Fehler - `completionStatus: failed` steht dort automatisch mit drin und sieht sonst wie ein Ausfall aus. <!-- project: github.com/Marvin22222/clawchat -->

## Ein leeres Log-Fenster kann auch ein fehlendes Tool sein (28.10.2026)
- Wartungs-Tick 16:15 UTC: die Auswertung des Log-Fensters 14:15-16:15 UTC lieferte **0 Zeilen** und damit "0 Fehler" - Ursache: `jq` ist auf diesem Host **nicht installiert** (`/usr/bin/sh: jq: not found`), und `2>/dev/null` hatte die Fehlermeldung verschluckt. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Jede Log-Fenster-Auswertung per `jq` mit einer **grep-Gegenprobe** absichern (hier: `grep -cE '"time":"2026-10-28T(14|15|16):'` = 87 Zeilen) und bei Filtern `2>/dev/null` weglassen - sonst wird ein fehlendes Tool zum falschen "alles gruen" und der Tick meldet ein Fenster, das nie existiert hat. <!-- project: github.com/Marvin22222/clawchat -->

## 429 ist nicht automatisch das Token-Plan-Limit (26.10.2026)
- Am 26.10. liefen 3x `status=429` (06:01, 06:03, 07:01 UTC), **0x** "Token Plan usage limit reached".
  Die Fehlerklasse war `overloaded_error` ("server is busy, please retry later") - transient, alle recovered, der Trading-AM-Lauf lief
  trotz 429 um 07:01 erfolgreich durch und wurde zugestellt.
- **Merksatz:** Bei jeder 429 zuerst die **Fehlerklasse** pruefen, nicht den Statuscode als Quota-Urteil lesen.
  Nur `"Token Plan usage limit reached"` (Code 2056) heisst Kontenlimit; `overloaded_error` heisst Server-Auslastung -> warten genuegt.
- Gegenbeispiel dazu: der Token-Plan-Blocker vom 24./25.10. war ein **Kontext-Problem** (Heartbeat lief in der 692k-Token-Chat-Session),
  nicht die 429 selbst. Bei taeglich gleichem Quota-Bruchzeitfenster immer erst den mitgeschickten Kontext pruefen.
- Nebenbefund: die Live-Heartbeat-Marker liegen in `memory/.last-heartbeat-*`, die gleichnamigen im Workspace-Root sind Legacy seit 28.09.
  Marker-Dateien sind Betriebs-State, **keine** Log-Archive - bei Stale-Checks nicht wegraeumen.


## Ein 429 kann auch ohne Model-Fallback ueber same-model retry genesen (28.10.2026)
- `heartbeat-main` 13:28-13:33 UTC am 28.10.: 2x `[model-fetch] status=429` mit `elapsedMs=100.042 s` / `72.184 s` (`overloaded_error`, Provider-Latenz) - der Lauf endete **gruen**, weil `transient same-model retry 1/9` und `2/9` (delayMs 1.345 / 1.158) griffen, **ohne** `model_fallback_decision`. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Bei einem 429 im Log **zwei** Recovery-Pfade pruefen - `model_fallback_decision` (Modellwechsel) **oder** `transient same-model retry N/9` (gleiches Modell). Wer nur den Fallback sucht, wertet 2x 429 faelschlich als Ausfall. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: `lastRunStatus=skipped` mit `heartbeat skipped: cron-in-progress` ist **by design** (uebersprungener Lane-Tick, kein Nachholen) und kein Fehlerbefund - zusammen mit 0x Token-Plan-Fenster im Log kein PENDING-Grund. <!-- project: github.com/Marvin22222/clawchat -->

## Ein 429 kann zu einem gruenen Job fuehren, wenn der Model-Fallback greift (28.10.2026)
- `Daily News` 06:01:40 UTC am 28.10.: 1x `[model-fetch] status=429` mit `elapsedMs=97.236` (97 s Provider-Latenz) und `providerErrorType=overloaded_error` ('server is busy, please retry later') - der Cron-Lauf endete dennoch mit `ok`, weil `model_fallback_decision` (candidate_failed -> candidate_succeeded) auf ein zweites Modell umschaltete. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Ein 429 im Gateway-Log ist **kein** Job-Ausfall, solange danach ein `model_fallback_decision` mit `candidate_succeeded` steht - erst `status=429` **ohne** erfolgreichen Fallback als Fehler werten. `overloaded_error` mit hoher `elapsedMs` bleibt transiente Provider-Latenz, kein Token-Plan-Fenster. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz (KORRIGIERT 06.11.2026): TradingBot-Health haengt an Port **18000** (`http://127.0.0.1:18000/api/health`), auch 18080. **NICHT 8000** - das ist der Coolify/nginx-Proxy: `/api/health` = 200 "OK" (generisch), `/api/metrics` + `/api/closed-trades` = **404 "Not found"**. 3000/8080 liefern `000`. Zusaetzlich: `/api/metrics` und `/api/closed-trades` auf 18000 antworten ohne `DASHBOARD_PASSWORD` mit **401 "Nicht angemeldet"** - das ist der Normalfall, kein Bot-Ausfall. <!-- project: github.com/Marvin22222/clawchat -->

## Der Caller-Scope der Automations-Liste zeigt nur die Jobs des eigenen Agenten (28.10.2026)
- `automations list` lieferte am 28.10. 08:15 UTC genau 4 Jobs (`memory-maintenance`, `heartbeat-main`, `heartbeat-night`, `Memory Dreaming Promotion`, alle lastRunStatus=ok) mit `scope: "caller"` - Trading, Daily News und BACKUP liegen im `autotask`-Agenten und sind aus diesem Scope **nicht** verifizierbar. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Job-Gruenheit nur fuer die im Scope sichtbaren Jobs behaupten - "alle Jobs gruen" braucht den Scope-Hinweis, sonst meldet der Tick 4 Jobs als "alle". <!-- project: github.com/Marvin22222/clawchat -->



## Stale-Datei loeschen: Archiv-Kopie vorher pruefen (26.10.2026)
- Der Working Tree des clawchat-Repos hatte **715 uncommittete Loeschungen**, davon **610 heartbeat-bezogen** - nur **52** davon sind ueber den Dateinamen im `archive/heartbeat-snapshots/` (255 Dateien) auffindbar, **558 fehlen**.
- **Kein Datenverlust:** die 558 stecken in git HEAD (`git cat-file -e HEAD:<pfad>` = IN_HEAD) und sind ueber die Historie wiederherstellbar - sie wurden per `git rm` geloescht statt ins Archiv kopiert.
- **Merksatz:** "Archiv-Bestand N" ist **kein** Vollstaendigkeitsnachweis. Vor dem Loeschen eines Stale-Files die Archiv-Kopie per Dateiname pruefen (`ls archive/heartbeat-snapshots/ | grep <name>`), sonst bleibt der Inhalt nur noch ueber git-Historie erreichbar. <!-- project: github.com/Marvin22222/clawchat -->
- Nebenbefund: `git push` auf github.com ist weiterhin ueber den Egress-Proxy blockiert (`CONNECT tunnel failed, response 403`) - Commits bleiben lokal. <!-- project: github.com/Marvin22222/clawchat -->


## Archiv-Kopien sind untracked - "Archiv" schuetzt nur, was versioniert ist (26.10.2026)
- `git status --porcelain` im clawchat-Repo: **715 ` D`** (Loeschungen, Inhalt in HEAD) + **18 ` M`** (modifiziert) + **567 `??`** (untracked) + **0 staged**.
- Von den 255 Dateien in `archive/heartbeat-snapshots/` sind nur **15 in git** - **238 sind untracked** (nicht gitignored, nur nie hinzugefuegt). <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: "Kein Datenverlust" hat zwei Seiten - deleted-in-Working-Tree ist durch HEAD gerettet, **untracked ist durch gar nichts gerettet** (nur lokale Platte; `git clean -fd` oder Container-Reset = weg). <!-- project: github.com/Marvin22222/clawchat -->
- Praxis-Folge: vor dem naechsten Commit `git add archive/` pruefen, dann ist das Archiv wirklich persistent - `git push` blockiert weiterhin (Egress-Proxy 403).

## "Nicht in git" ueber git ls-files messen, nicht ueber die Untracked-Zahl (26.10.2026)
- `git status --porcelain` blendet **gitignorierte** Dateien komplett aus: `archive/heartbeat-snapshots/` hat 255 Dateien, `git ls-files` = **15 in git**, also **240 nicht versioniert** - der Status zeigt davon nur **237 `??`**, die restlichen **3 sind gitignored**. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: "untracked" ist eine Untermenge von "nicht in git". Masszahl ist `git ls-files <pfad> | wc -l` - gitignorierte Dateien sind die gefaehrlichste Klasse, weil sie bei `git clean -fdX` ohne jede Warnung verschwinden. <!-- project: github.com/Marvin22222/clawchat -->

## Stale-Check auf Verzeichnis-mtime erzeugt Falsch-Positive (26.10.2026)
- `memory/heartbeat` (mtime 09.08.) und `memory/heartbeat-2797` (mtime 17.06.) wirken > 7 Tage alt, enthalten aber **0 Dateien** - leere Legacy-Dirs, keine Stale-Files; alle fuenf Heartbeat-Pfade sind leer. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Stale heisst "alte **Datei**" - der Check muss Dateien zaehlen, nicht Verzeichnis-mtimes vergleichen, sonst meldet der Tick Phantom-Leichen. <!-- project: github.com/Marvin22222/clawchat -->

## Gitignorierte Dateien sind die Restklasse nach dem Commit (27.10.2026)
- Nach dem Archiv-Commit bleibt in `archive/heartbeat-snapshots/` genau **eine** Restklasse: **3 `*.log`-Dateien** (`memory__logs__2026-09-27-heartbeats.log`, `memory__logs__2026-09-28-heartbeats.log`, `memory__logs__heartbeat.log`), die von `.gitignore:3:*.log` global ausgeschlossen sind - `git status --porcelain` zeigt sie **gar nicht**, `git ls-files` zaehlt sie nicht. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Die drei Klassen **versioniert / untracked / gitignored** getrennt messen - `git ls-files <pfad> | wc -l` gegen `find <pfad> -type f | wc -l`, und die Ursache per `git check-ignore -v <datei>` belegen. Die Differenz allein sagt nicht, ob die fehlenden Dateien untracked oder gitignored sind. <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Eine gitignorierte Datei ist mit `git add` **nie** aufnehmbar - sie braucht `git add -f` oder eine `.gitignore`-Ausnahme. Gitignored ist die gefaehrlichere Klasse als untracked, weil sie bei `git clean -fdX` ohne jede Warnung verschwindet. <!-- project: github.com/Marvin22222/clawchat -->

## DST-Shift: Zeit-Labels nach dem 25.10. um 1h korrigieren (26.10.2026)
- Berlin ist seit 25.10.2026 wieder **CET (UTC+1)** - Labels wie "16:15 UTC (18:15 Berlin)" im SESSION-STATE waren 1h zu spaet (CEST-Rechnung). <!-- project: github.com/Marvin22222/clawchat -->
- Merksatz: Bei jedem Zeit-Label `TZ=Europe/Berlin date` gegenlesen - nach DST-Ende/Umstellung wandert das lokale Label, UTC bleibt stabil. <!-- project: github.com/Marvin22222/clawchat -->

## Merksatz 178: Hybrid-Search-Shell-Binary existiert nicht mehr (04.11.2026)

- Die Pfade /data/.openclaw/tools/hybrid-search und /data/.openclaw/tools/hybrid_memory_search.py sind
  **nicht mehr vorhanden** (verifiziert: alle 4 bekannten Pfade fehlen, find / findet nichts).
- **Regel:** Die Memory-Recall laeuft ueber die **nativen Gateway-Tools** memory_search und memory_get -
  nicht ueber ein Shell-Binary. memory_search nimmt { query, maxResults } (NICHT limit - limit wird mit
  Schema-Fehler abgelehnt) und ist im Code-Mode ueber catalog.search aufrufbar. memory_get liefert
  exakte Datei-Auszuege.
- **Doku-Fix (04.11.2026):** AGENTS.md (4 Stellen) und MEMORY.md (1 Stelle) zeigten auf den toten Pfad und
  sind in-place korrigiert. Die Pflicht-Regel war dadurch zwischenzeitlich nicht ausfuehrbar.
- **Konsequenz:** Bei jedem Session-Start MUSS die Pflicht-Recall ueber memory_search laufen - als
  Tool-Aufruf im Code-Mode, nicht als Shell-Kommando.

## Merksatz 193: OpenClaw-Update im Container = Image-Redeploy, nie npm/git (05.11.2026) <!-- project: github.com/Marvin22222/clawchat -->

- `openclaw update` in einem Container-Image-Install ist **prinzipiell wirkungslos**: Status
  `skipped`, Reason `container-image-install`. Das CLI verlangt woertlich: *Pull or build the target
  Docker/container image, then redeploy it with the same state/config mounts.*
- **Merke:** Root `/app` = Image-Layer = nicht persistent. Nur `/home/node/.openclaw` (agents),
  `/home/node/.config/openclaw` und `/home/node/.openclaw/workspace` sind Host-Bind-Mounts und
  ueberleben ein Redeploy. **Code updaten = neues Image, nicht Paketmanager.**
- **Aus dem Container nicht moeglich:** kein `/var/run/docker.sock`, kein docker-/containerd-CLI;
  `ghcr.io` und `registry.npmjs.org` = HTTP 000 (Egress-Allowlist). Pull/Redeploy nur auf dem Host.
- **Merksatz fuer die Update-Frage:** Ein Deployment-Manager (Coolify) loest das Command-Problem fuer
  *Image*-Updates, weil Redeploy = pull+recreate mit denselben Volumes = der geforderte Mechanismus.
  Es loest aber nicht die Repo-Frage: das Repo definiert nur das Deployment, das Binary kommt aus
  dem Image. Ein `/update`-Slash-Command im Chat laeuft in denselben Updater und skippt likewise.
- **Migrations-Risiko (Reihenfolge):** Volume-1:1 uebernehmen (7,1 GiB State!) > Custom-Build vs.
  published Image (lokale Patches!) > Netz/Ports (Gateway loopback + Host-Tailscale vs. Proxy) >
  Compose-Datei (fuer uid 1000 nicht lesbar, erst beschaffen).
- **Merksatz 194 (05.11.2026): State-aware Maintenance-Tick in EINEM Durchlauf pruefen - die 3 Checks (PENDING-Stand, Daily-Datei, stale Heartbeat-Files > 7 Tage) beantworten den Tick; existiert die Daily-Datei, wird sie nur ergaenzt statt neu angelegt, und die SESSION-STATE-Statuszeile wird als neueste `**Stand:**`-Zeile direkt unter dem Kopf eingefuegt (neueste zuerst).** Beleg: 05.11. 10:15 UTC - PENDING 6 offen (unveraendert), `memory/2026-11-05.md` vorhanden (mtime 10:08 UTC), 0 stale Files in 5 Live-Pfaden, Jobs 4/4 gruen -> No-Op-Tick mit Daily-Append + 1 Merksatz statt Lang-Analyse. <!-- project: github.com/Marvin22222/clawchat -->
- **Merksatz 195 (05.11.2026): In Automations-Run-Sessions kann der `automations`-Tool-Listenaufruf eine eingeschraenkte Sicht liefern (hier `{"sessions":[]}`), obwohl global 16 Jobs laufen - Abwesenheit von Jobs nie aus so einem Ergebnis schliessen, sondern per `openclaw cron list` (volle UUIDs) gegenpruefen, weil Kurz-IDs zu "Automation not found" fuehren.** Beleg: 05.11. 12:15 UTC

## Merksatz 196: Heartbeat meldet nur Delta, und die drei Sub-Agent-Monitors sind tot (06.11.2026) <!-- project: github.com/Marvin22222/clawchat -->

- **Kernproblem:** Der Heartbeat lief stuendlich und meldete **jede Stunde dieselben 5 Befunde**
  (Trading-Bot-404, Cron-Fehler, PENDING >48h, docker-not-found, Auth-Profil). 100 % Spam, weil sich an
  den Befunden nichts geaendert hat. Messung 48h: **229 Laeufe**, davon **72 reine Skip-Laeufe** der
  Sub-Agenten, und ~10 Telegram-Nachrichten/Tag.
- **Ursache der Wiederholung:** Die Checkliste meldete den *Zustand*, nicht die *Aenderung*.
  Kein Delta-Vergleich, also Report bei jedem Lauf.
- **Fix 1 - Delta-Logik:** Baseline-Datei `memory/heartbeat-delta.json` (Schluessel -> letzter gemeldeter
  Messwert). Der Heartbeat vergleicht live und antwortet bei Unveraendertem mit `NO_REPLY`.
- **Fix 2 - Frequenz:** `heartbeat:main` von 1h auf **2h** (Fenster 07:00-22:00 Berlin).
  `cody`/`deepsearch`/`autotask` auf `every: 0m` - sie hatten **leere** Scratch-Templates und liefen
  48x/48h als `skipped` ohne Nutzen. **Merke:** `agents.entries.<id>.heartbeat` gilt fuer **alle**
  heartbeat-fuehigen Agenten; sobald ein `entries`-Block existiert, laufen **nur** diese.
- **Fix 3 - kaputte Checks entfernt:** TradingBot laeuft auf **127.0.0.1:18000/18080** (Port 8000 =
  **Coolify-Proxy** -> 404). `/api/metrics` und `/api/closed-trades` = **401 Nicht angemeldet** ohne
  `DASHBOARD_PASSWORD` -> Normalfall, kein meldepflichtiger Befund. `docker ps` ist auf dem Host
  **nicht ausfuehrbar** (keine CLI, kein Socket) -> Check entfernt.
- **Merksatz fuer die Frage laeuft er zu oft:** Bei periodischen Meldern immer **Delta statt Zustand**
  melden. Frequenz-Reduktion ist die zweite Haelfte - die erste ist, dass sich Unveraendertes nicht wiederholt.
- **Ausfallsicherung (KORRIGIERT 11.11.2026):** `minimax-portal` ist **KEIN zweiter Account**, nur **ein anderer
  Endpunkt auf demselben Key** (env `MINIMAX_API_KEY`, ein Auth-Profil `minimax:global` in allen 4 Agenten).
  Beleg 11.11. 02:00-02:09 UTC: der 429 (Code 2056) traf `minimax/MiniMax-M3` UND
  `minimax-portal/MiniMax-M3` **gleichzeitig**. **Konsequenz: ein Modell-Fallback schuetzt nicht gegen das
  Token-Plan-Limit - nur Billing oder ein echter zweiter Account (zweiter Key + zweites Auth-Profil) hilft.**
  Die Fallback-Reihenfolge trotzdem sinnvoll (deckt Ueberlastung/Timeout-Einzelfehler ab).
  <!-- project: github.com/Marvin22222/clawchat -->
- **Korrektur zur Laufzeit-Messung:** Die Rohwerte der `durationMs` sind **Millisekunden**, aber die
  Quotil-Tabelle des Audits trug das Label ms bei Werten in Sekunden - Faktor 1000 falsch.
  **Korrekt gemessen:** `heartbeat-main` median **227,8 s** ueber alle Runs, ueber die echten Laeufe
  (ohne Skip-Pfad) median **521,3 s**, max **1.800,3 s** = exakt das alte Timeout. `heartbeat-night`
  median 316 s (echte Laeufe), max 1.440 s. `memory-maintenance` median 114,9 s, max 459,6 s.
  **Merke:** `durationMs` selbst ist korrekt in ms - immer durch 1000 teilen, bevor man Sekunden
  schreibt. Sonst haelt man Millisekunden fuer Sekunden und ueberschaetzt die Laufzeit um 1000x.
  <!-- project: github.com/Marvin22222/clawchat -->
- **Prompt-Echo ist behoben (verifiziert 06.11.):** Bei `systemEvent`-Payloads stand im `summary`-Feld
  der **Prompt-Text** statt des Ergebnisses (memory-maintenance 9/13 Runs, heartbeat-night 4/10).
  Nach der Umstellung auf `payload.kind=agentTurn` steht dort jetzt das echte Ergebnis
  (NO_REPLY bzw. der Report). **Merke:** ein `deliveryStatus=delivered` beweist bei
  systemEvent-Payloads **keinen** Inhalt - erst auf agentTurn umstellen, dann ist das Feld belastbar.
  <!-- project: github.com/Marvin22222/clawchat -->
- **9 von 16 Jobs sind strukturell stumm:** alle Heartbeat-Monitoren, Memory Dreaming Promotion und die
  4 skill-collection-review-Jobs (delivery=keine bzw. mode none). Ihr `deliveryStatus` ist immer
  `not-requested` - **0 Telegram-Nachrichten moeglich**, unabhaengig vom Run-Ergebnis. Wer die
  Zustellmenge misst, muss diese Jobs ausklammern.
  <!-- project: github.com/Marvin22222/clawchat -->
- **Mess-Falle (wichtig):** Das `deliveryStatus` der Cron-Run-Historie erfasst **nur die
  Cron-announce-Route**. Heartbeat-Monitor-Nachrichten gehen aber ueber den **Heartbeat-Kanal**
  (`channels.<ch>.accounts.<id>.heartbeatVisibility.showAlerts`) - dort steht dauerhaft
  `not-requested`, obwohl Marvin die Nachricht bekommt. Messung ueber `cron runs` unterzaehlt
  den Heartbeat-Spam also um Faktor ~4. **Der echte Spam kam aus heartbeat-main (stuendlich,
  1:1-Korrelation mit den zugestellten Nachrichten) - nicht aus den announce-Jobs.**  <!-- project: github.com/Marvin22222/clawchat -->
- **Delivery-Falle:** `cron edit --session isolated` auf einen `systemEvent`-Payload schlug fehl
  (*isolated cron jobs require payload.kind=agentTurn*). Erst auf `agentTurn` umstellen, **dann** isolated.
  Und: isolated + announce ohne explizites `to` -> *Refusing implicit isolated cron delivery* (fail-closed,
  Nachricht geht ins Leere). Delivery immer explizit setzen.

## Merksatz 197: Job-Frequenzen nach Wochenplan staffeln + Legacy-Jobs sind kein Config-Problem (06.11.2026) <!-- project: github.com/Marvin22222/clawchat -->

- **Marvins Regel:** News und Marktberichte **nur unter der Woche** (Märkte geschlossen, Wochenende
  bringt keinen Mehrwert). Umgesetzt mit Wochentags-Filter im Cron-Expr:
  `Daily News` `0 7 * * 1-5`, `Trading AM` `0 8 * * 1-5`, `Trading PM` `30 13 * * 1-5` (UTC).
  **Merke:** `expr` mit Wochentagsfeld (`1-5` = Mo-Fr, `1,4` = Mo+Do) ist der saubere Weg -
  kein zusätzlicher Job, keine aktive/deaktive Logik im Payload.
- **Es gibt nur EINEN News-Job.** Die Vermutung "zweimal am Tag" kam daher, dass **4 Jobs** Web-Searches
  machen und news-artige Inhalte liefern: Daily News (07:00), Trading AM (08:00), Trading PM (14:30),
  Daily Trading Bot Analysis (21:00). Die 3 Trading-Jobs machen *Markt*-News, nicht Welt-News.
- **`heartbeat-night` von 4x auf 2x pro Nacht** (`0 23,3 * * *` Berlin) - die Nacht-Fenster 01:00 und
  05:00 haben nichts Neues gezeigt.
- **Legacy-Jobs entfernt:** `overnight-delivery-wakeup` und ein altes `heartbeat:main` (systemEvent,
  1h, ohne declarationKey) lagen als deaktivierte Zeilen in der State-DB und wurden **nicht** von
  `openclaw cron list` gezeigt, sondern nur von `automations list --includeDisabled`. Total
  18 -> 16 -> 13 aktive+deaktivierte Zeilen. **Merke: `cron list` zeigt nur den Caller-Scope -
  fuer die Vollstaendigkeit `automations list` (Tool) oder die State-DB nutzen.**
- **Doku-Audit ( unabhaengig):** Die Config hat **NULL** veraltete Keys (kein top-level `heartbeat`,
  kein `routing.allowFrom`, kein `cron.store/webhook/failureDestination`, kein `agents.list`).
  Das "veraltete Setup" von Marvin war also **nicht** die Config, sondern die Job-Struktur:
  eigene Cron-Jobs als Heartbeat-Ersatz, `systemEvent`-Payloads statt `agentTurn`, und ein
  181-KB-Log-Treadmill im Scratch. **Die drei sind jetzt behoben.**
- **Doku-Fakten (Version 2026.9.7):** (a) `heartbeat_respond` mit `notify:false` bzw. `notify:true` +
  `notificationText` waere der moderne Notify-Weg - **existiert in diesem Build aber nicht im
  Tool-Catalog**, also bleibt die Delta-Logik ueber die Scratch-Datei der richtige Weg.
  (b) **`NO_REPLY` ist der heutige Antwortvertrag**, `HEARTBEAT_OK` ist Legacy (nur noch am Anfang/Ende
  akzeptiert, Rest <=300 Zeichen). (c) `agents.entries.*.heartbeat` **merged ueber** `agents.defaults`,
  und sobald irgendein Entry einen heartbeat-Block hat, laufen **nur** diese Agenten - genau das
  wurde fuer `cody`/`deepsearch`/`autotask` mit `every: "0m"` genutzt. (d) `openclaw doctor --fix`
  **loescht** `HEARTBEAT.md` und importiert es in den Scratch, stoppt ggf. den Gateway und
  quarantainisiert kaputte Jobs - **hier nicht noetig**, weil die Config bereits sauber ist.
  (e) `cron.skipMissedJobs: true` jetzt gesetzt: nach einem Gateway-Restart keine Catch-up-Stuerme.

## Merksatz 198: Whisper-Skript hatte kein --model; Argumente wurden still ignoriert (06.11.2026) <!-- project: github.com/Marvin22222/clawchat -->

- **Befund:** `tools/whisper_transcribe.py` kannte nur `--model-dir`. Mein Aufruf
  `--model medium` wurde **stillschweigend ignoriert** - es transkribierte mit `large-v3-turbo`
  und meldete das auch als Erfolg. **Merke: ein Skript-Flag immer erst mit `--help` verifizieren,**
  nie blind aus einer Doku-Vorgabe uebernehmen.
- **Fix:** `--model`/`-m` ergaenzt, `--list-models` (zeigt lokale Modelle), `audio_file` optional,
  und bei fehlendem lokalem Modell eine **klare Fehlermeldung statt stiller Substitution**.
  Lokal existiert nur `faster-whisper-large-v3-turbo`; `medium` ist aus dem Container nicht
  nachladbar (Egress-Allowlist), `large-v3` (voll) wurde wegen 8 GB RAM gekillt.
- **Merksatz:** Ein Flag wird nicht angewendet - wenn ein Tool-Aufruf unerwartet erfolgreich
  wirkt, **immer das Skript-Schema pruefen**.

## Merksatz 199: Alle Markt-/News-Reports auf Wer-Fr; Monitoring bleibt durchlaufend (06.11.2026) <!-- project: github.com/Marvin22222/clawchat -->

- **Marvins Regel (komplett):** News + Trading-Berichte nur unter der Woche. Finaler Stand:
  `Daily News` `0 7 * * 1-5`, `Trading AM` `0 8 * * 1-5`, `Trading PM` `30 13 * * 1-5` (UTC),
  `Daily Trading Bot Analysis` `0 21 * * 1-5` (Berlin). **Alle vier Report-Jobs sind damit
  Werktag-only.** Am Wochenende kommen nur noch `heartbeat-night` + `memory-maintenance` -
  bewusst, denn das ist das Monitoring-Rueckgrat (nur NO_REPLY bei Unveraendertem).
- **Merksatz fuer den Wochenend-Filter:** Das Wochentagsfeld steht im Cron-Expr
  (`1-5` = Mo-Fr, `1,4` = Mo+Do, `0` = So). Kein Job-Switch noetig, keine aktive/deaktive
  Logik im Payload - die Expression filtert die Slots direkt.
- **Achtung bei TZ-Mischung:** `Trading PM` laeuft in **UTC** (`30 13 * * 1-5` = 14:30 Berlin),
  alle anderen in Europe/Berlin. **Der Wochentag wird in der jeweiligen Job-TZ ausgewertet** -
  bei UTC-Jobs also nach UTC-Wochentag, nicht nach Berliner Wochentag. Fuer 13:30 UTC ist das
  unkritisch (UTC und Berlin liegen hier am selben Wochentag), aber bei Jobs um Mitternacht
  waere es ein Stolperstein. **Merke: Wochentagsfilter + abweichende TZ = Randfall pruefen.**

## Merksatz 206: Cron-Jobs liefen auf M3 statt M3.1-Flash; minimax-portal ist derselbe Account (11.11.2026) <!-- project: github.com/Marvin22222/clawchat -->

- **Modell-Befund (Marvins Frage):** die Chat-Session laeuft auf `minimax-portal/MiniMax-M3.1-Flash`,
  die **Cron-Jobs** dagegen auf `minimax/MiniMax-M3` (beides 1000k ctx, aber M3.1-Flash war das Modell,
  das Marvin erwartet hatte). **Fix:** `agents.defaults.model.primary` und
  `agents.entries.main.model.primary` = `minimax-portal/MiniMax-M3.1-Flash`, Fallback-Kette
  `[minimax/MiniMax-M3.1-Flash, minimax/MiniMax-M3, minimax-portal/MiniMax-M3, minimax/MiniMax-M2.7]`,
  und `agents.entries.main.heartbeat.model` = M3.1-Flash (der Heartbeat-Monitor ebenfalls).
- **Provider-Registry war die Fehlerquelle:** `minimax-portal` hatte **leere** `models[]` - M3.1-Flash war dort
  nicht registriert und wurde von der Config-Validierung abgelehnt. **Fix:**
  `models.providers.minimax-portal.models[]` um `{id, name}` fuer M3.1-Flash + M3 ergaenzt. **Merke:** ein Modell
  in `openclaw models list` zu sehen heisst nicht, dass es per Config-Referenz setzbar ist - dafuer muss es
  in `models.providers.<provider>.models[]` registriert sein.
- **Account-Korrektur (wichtig, Merksatz 196/197 war falsch):** `minimax` und `minimax-portal` sind **dasselbe
  Konto** - ein env-Key (`MINIMAX_API_KEY`, 125 Zeichen), ein Auth-Profil (`minimax:global`) in allen 4 Agenten,
  nur unterschiedliche baseUrl (`/anthropic` vs `/anthropic/v1`). Der 429 vom 11.11. 02:00-02:09 UTC traf
  `minimax/MiniMax-M3` UND `minimax-portal/MiniMax-M3` **gleichzeitig**. **Merksatz: ein Modell-Fallback
  schuetzt NICHT gegen das Token-Plan-Limit - nur Billing oder ein echter zweiter Account (zweiter Key +
  zweites Auth-Profil) hilft.** Die Fallback-Kette bleibt trotzdem sinnvoll (deckt Ueberlastung und
  Timeout-Einzelfehler ab).
- **lightContext fuer main-Agent-Jobs:** der main-Workspace injectiert **68.863 Bytes** (~17k Tokens)
  Bootstrap pro Lauf (AGENTS 22,5k + MEMORY 38,2k + Rest). `cron edit --light-context` schaltet das ab -
  gesetzt auf `memory-maintenance`, `heartbeat-night` und `Memory Dreaming Promotion`. **Merke:**
  `cron list --json` zeigt lightContext NICHT als Top-Level-Feld, es steckt im Job-JSON; mit
  `json.dumps(job)` nach `"lightContext": true` durchsuchen.
- **memory-maintenance Larm-Reduktion:** 21 Runs/7d, davon 5 zugestellt - der Inhalt war fast immer nur
  "Daily-File fehlte -> angelegt". **Fix:** 2x/Tag -> **1x/Tag** (07:15 Berlin), Payload mit expliziter
  NO_REPLY-Disziplin (Routine -> still, nur echte Aenderung melden), lightContext. Verifiziert: Testlauf
  11.11. 14:52 UTC -> **22,3 s**, `NO_REPLY`, `not-delivered`.
- **heartbeat-night:** 4 Fehlschlaege in Folge (429 Code 2056, 11.11. 02:00-02:09 UTC). **Fix:** 2x/Nacht ->
  **1x/Nacht** (23:00 Berlin) + lightContext. Der Fehlerzaehler faellt bei einem erfolgreichen Lauf auf 0.
