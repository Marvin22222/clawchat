# Heartbeat #3328 — 2026-06-28 19:56 UTC (21:56 CEST Berlin So)

## Status: ⚪ OBSERVE-MODE (kein User-Notify)

**Trigger:** OpenClaw Cron Heartbeat (auto, alle 30min)

**API-Snapshot (19:56 UTC):**
| Endpoint | Result | Trend (vs #3327) |
|---|---|---|
| /api/health | 200 OK (149ms) | ✅ stabil |
| /api/trades | count:0, hasSession:true | ✅ stabil |
| /api/balance | $773.35 | ✅ stabil |
| /api/metrics | 1265 trades, -$577.21, WR 39.7% (3076ms slow) | ✅ **IDENTISCH** zu #3327 |
| /api/closed-trades?days=1 | 0 trades | ✅ bestätigt kein realer Trade |
| /api/closed-trades?days=7 | 43 trades, PF 0.48, -$92.15 | ✅ unverändert |

**Bot-State:**
- 0 Open Positions (FLAT seit ~76.7h)
- Balance $773.35 stabil, DD -22.67%
- 20% Auto-Stop überschritten (Mechanismus fehlt)
- Money-Risk: 🟢 KEIN (Bot FLAT, Markt closed)

**Beobachtung:** Erste HB seit Tagen wo KEIN Counter-Drift in 30min! 1265/-577.21/WR 39.7%/758/502 — bit-identisch zu #3327. capital.com Reaggregation scheint pausiert oder abgeschlossen. /api/metrics slow 3s (capital.com Backend-Latenz, normal Sonntag).

**Standing Rule aktiv:** Marvin 40+ Tage offline + So 21:56 Berlin → OBSERVE-MODE PFLICHT, kein Notify.

**Nächste Event:** Mo 29.06 14:30 UTC = US-Markt-Open (~18.5h). Auto-Stop HARD fehlt weiterhin → kritisch.

**Action:** Keine — nur Beobachtung. SESSION-STATE.md + heartbeat-state.json aktualisiert.