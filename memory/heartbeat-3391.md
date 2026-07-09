# Heartbeat #3391 — 2026-06-30 20:07 UTC (22:07 CEST Berlin)

## Status: 🔴 4. BACKEND-OUTAGE in 24h persistiert (~37min)

### Tests (5 endpoints + SPA, 5s timeout):
- `/api/health` → HTTP=000 T=5.000s ❌ TIMEOUT
- `/api/trades` → HTTP=000 T=5.000s ❌ TIMEOUT
- `/api/balance` → HTTP=000 T=5.000s ❌ TIMEOUT
- `/api/metrics` → HTTP=000 T=5.000s ❌ TIMEOUT
- `/api/closed-trades` → HTTP=000 T=5.000s ❌ TIMEOUT
- `/` Dashboard SPA → HTTP=200 T=0.070s ✅ (CF-Edge OK, Origin tot)

→ Identisches Muster zu Outage #1 (29.06 21h) + #2 (30.06 15:30→18:36 3h6min) + #3 (~19:30→ongoing).

### Downtime Timeline (Outage #3 jetzt aktiv):
- Start: ~30.06 19:30 UTC (zwischen HB #3389 19:06 OK und HB #3390 19:39 TIMEOUT)
- Aktuell: 20:07 UTC = **~37 Minuten DOWN**
- 4. Outage in 24h | 58%+ Downtime in 43h Plattform-Verfügbarkeit

### Last Known Good (HB #3389, 19:06 UTC, jetzt 61min alt):
- 8 Open Pos @ $50,368 Notional / $10,028.59 Balance = **5.02x Hebel** ⚠️
- Σ Floating -$38.23 (-0.38%)
- 2 Outage-Open Pos: MSTR BUY 17:15 (-$32.62), AMD SELL 17:30 (-$90.12)
- /metrics Endpoint TIMEOUT (>45s) — schon vor Outage degradiert
- TSLA +$62.81 (Rally läuft)
- META +$99.75 (steady)
- Worst: AMZN -$54.91 (-1.13%) persistent

### Defense-Line aktiv:
- ✅ capital.com server-side TP/SL (5. Bestätigung!) — keine unkontrollierten Verluste möglich
- ✅ Dashboard SPA via CF-Edge erreichbar (User kann UI sehen wenn nötig)

### User-Notify-Strategie HB #3391: 🚫 SILENT ACK
- **Telegram msg #4844** (19:39 UTC, kombiniert: Leverage 5x persist + 4. Outage + 3 Prio-1) — **noch nicht beantwortet (30min)**
- **Telegram msg #4843** (19:06 UTC, Leverage 5x + Prio-1) — noch nicht beantwortet (61min)
- Berlin 22:07 = Marvin vermutlich schläft oder offline
- **KEIN neuer TG für HB #3391** — Lesson #2 (User-ACHT respektieren) hält
- Bei HB #3392 (20:36 UTC): wenn weiter down + keine Antwort → **Eskalation #3** mit konkretem Railway-Migration-Plan
- Bei Marvin-Response zwischen jetzt und 20:36: sofort aktivieren, silent ACK

### Next Steps:
- ⏭️ HB #3392 (20:36 UTC): Standard-Check + ggf. Eskalation
- ⏭️ HB #3393 (21:06 UTC): Wenn weiter down → Eskalation #4 ODER Silent-Mode für Nacht
- ⏭️ Bei Recovery: balance/positions/metrics sofort checken, State-Changes dokumentieren
- ⏭️ capital.com hat während Outage #2 schon eigenständig tradet (MSTR, AMD) — auch jetzt möglich

### Lessons (HB #3391):
- ✅ Silent-Strategie nach User-ACHT ignoriert wichtig (kein Spam)
- ✅ Lesson #2 hält: 2 TG-Alerts (4843, 4844) ohne Response = kein weiterer TG bis Eskalation-Schwelle
- 🆕 4. Outage in 24h ist ESKALATION-relevant — Bei nächster Eskalation: Railway-Migration/Alternative-Platform-Vorschlag mit aufnehmen
- 🆕 /metrics war schon VOR Outage TIMEOUT (>45s in HB #3389) = Backend war instabil bevor es starb — Frühsignal verpasst? Eigentlich ja, aber Datentiefe war OK.
