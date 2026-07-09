# Heartbeat #3277 — 2026-06-27 07:56 UTC (09:56 Berlin Sa)

## 🔴 API-DEGRADATION PERSISTENZ (Tag 1, 150min seit #3273)

**60min seit #3276 (06:56 UTC):** capital.com Backend bleibt kaputt. KEINE Erholung.
**Im Gegenteil:** Weitere Endpoints werden langsamer (Trades, Balance).

### API-Status (Truth, 07:56 UTC)
| Endpoint | Status | Response Time | Wert | Δ vs #3276 | Bewertung |
|---|---|---|---|---|---|
| `/api/health` | 200 OK | **73ms** | `{"status":"ok"}` | -22ms | ✅ Stabil |
| `/api/trades` | 200 OK | **2.146s** ⚠️ | `count:0, hasSession:true` | neu: langsam | ⚠️ Session-Refresh aktiv? |
| `/api/balance` | 200 OK | **2.127s** ⚠️ | `balance:null, hasSession:true` | neu: langsam | ⚠️ |
| `/api/metrics` | 200 OK | **10.872s** 🚨 | `source:"none"`, alles 0 | **68ms → 10.87s** | 🚨 TIMEOUT EXPLODIERT |
| `/api/closed-trades?days=7` | **502** | 7.08s | "error code: 502" | 8.55s → 7.08s | 🚨 Backend-Crash |
| `/` (Dashboard) | 200 OK | n/a | Vite SPA | stabil | ✅ Frontend |

### 🔴 NEUE BEOBACHTUNG: Trades + Balance jetzt auch langsam
- #3276 (06:56): trades ~schnell, balance ~335ms
- #3277 (07:56): trades **2.15s**, balance **2.13s**
- → Vermutung: capital.com Session-Refresh aktiv versucht, blockiert alle Endpoints mit capital.com-Calls
- → Auch Endpoints die sonst schnell waren (trades, balance) warten jetzt auf capital.com

### 🔴 NEUE BEOBACHTUNG: metrics Timeout-Pattern wieder schlimmer
- #3272 (04:56): ~80ms
- #3273 (05:26): ~200-500ms
- #3274 (05:56): 16.598s
- #3276 (06:56): 68ms ← Erholung?
- #3277 (07:56): **10.872s** ← wieder schlimm
- → Backend-Code-Pfad NICHT-deterministisch (Race-Condition zwischen Refresh-Versuch und Response)

### Bot-Status
- **Open Positions:** 0 (FLAT seit ~64.7h = 2.7 Tage, seit 2026-06-24 15:14:26 UTC)
- **Letzter bekannter Balance:** $773.35 (aus #3272, jetzt nicht mehr abrufbar)
- **Money-Risk jetzt:** ⚪ KEIN (Bot FLAT, 0 Open Positions)
- **Implizite Auto-Pause:** capital.com Datenverlust = Bot kann nicht handeln

### Diff vs #3276 (06:56 UTC, vor 60min)
- 🔴 KEINE Erholung — Degradation stabil/schlimmer
- 🔴 trades Response: schnell → **2.15s** (NEU betroffen)
- 🔴 balance Response: 335ms → **2.13s** (NEU betroffen)
- 🔴 metrics Response: 68ms → **10.87s** (wieder verschlechtert)
- 🟢 health bleibt unter 100ms
- 🟢 Frontend weiter erreichbar
- 🟢 closed-trades 502 bleibt 502

### Diagnose-Hypothese (Update)
**Refresh-Schleife:** Backend versucht aktiv capital.com Session zu refreshen → blockiert alle Endpoints die capital.com anfragen:
1. Session-Refresh call → capital.com antwortet nicht / 401 / timeout (10s+)
2. `/api/metrics` → wartet 10s auf capital.com → fallback → 10.87s
3. `/api/closed-trades` → wirft unbehandelte Exception → 502 nach 7s
4. `/api/trades`, `/api/balance` → Session-Refresh blockt sie mit (2s)
5. `/api/health` → kein capital.com Call → 73ms (schnell)

**Sekundäre Hypothese:** capital.com hat Endpoint-Änderungen oder Auth-Probleme. Status-Page checken wäre nötig (bei User-Return).

### Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline, Standing Rule, kein User-Notify.
Samstag Vormittag 09:56 Berlin — Wochenende.

### Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE)
→ DOKUMENTIERT in heartbeat-state.json
→ Prio-1 bei User-Return:
   1. Bot-Prozess neustarten (oft reicht für Session-Reset)
   2. capital.com API-Health extern checken
   3. Code-Pfad Session-Refresh debuggen + 502 Fallback einbauen

### Open Items (aktualisiert)
1. 🚨 **API-DEGRADATION PERSISTIERT** (Tag 1, 150min) — wird SCHLIMMER statt besser
2. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
3. Auto-Stop implementieren (DD > 20%)
4. TP-Bug fixen (AMD/META)
5. MSTR hard-blacklisten (8/8 Loss 7d)

## Next
Auto-Check in 30min (HB #3278). Erwartung: Degradation bleibt. Wenn Auto-Refresh alle 1h greift und Session-Reset kommt, kann es sich erholen. Sonst wartet auf User-Return.