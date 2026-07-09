# HB #3077 — 2026-06-21 19:56 UTC (So, 21:56 Berlin)

## API-Check (Trading Bot) — vs #3076 (vor ~1h)
- /api/health: ✅ ok
- /api/balance: $866.27 (flat, unverändert)
- /api/trades: 0 open
- /api/metrics (capital.com source):
  - All-time: **1247 trades** (vs #3076 1246, **+1**), WR 39.5% (493W/748L, sum=1241 ≠ 1247 → **6-trade reconciliation gap**), PF 0.76 (vs 0.75, +0.01), totalPnl **-$635.50** (vs -$655.75, **+$20.25**)
- /api/closed-trades?days=7: 63 trades, 23W/40L, WR 36.5%, PF 0.48, totalPnl -$118.26 (unverändert)
- Last trade timestamp: **2026-06-18T10:31:23Z** (AMZN +$14.08) — unverändert seit #3076

## Beobachtung
- **FLAT-Dauer: ~81h 25min** (von 18.06 10:31 → 21.06 19:56 = 3 Tage 9h 25min)
- 4. Tag in Folge ohne neuen Trade
- Interessant: totalProfit +$20.25 UP ohne neuen Trade → capital.com reconciliation drift (zieht wohl einen Fee-Refund oder Fee-Rebate raus, oder ein Trade wurde nachträglich positiver gebucht als in unserer DB)
- Kein neuer Trade, keine Positions, kein Action vom Bot
- Sonntag Abend 21:56 Berlin — Marvin Offline-Range

## Status vs #3076
| Metrik | #3076 | #3077 | Δ |
|---|---|---|---|
| Balance | $866.27 | $866.27 | flat |
| Open | 0 | 0 | flat |
| All-time trades | 1246 | 1247 | +1 (recon) |
| WR | 39.4% | 39.5% | +0.1pp |
| PF | 0.75 | 0.76 | +0.01 |
| totalPnl | -$655.75 | -$635.50 | +$20.25 (recon UP) |
| Last trade | 18.06 10:31 | 18.06 10:31 | same |

→ **Keine wesentliche Änderung.** Bot idle, PnL-Drift nur reconciliation.

## Aktion
- heartbeat-state.json aktualisiert
- Kein Notify (OBSERVE-MODE, Marvin offline, Status unverändert)
- Sonntag-Abend, nichts Neues → still bleiben
- HEARTBEAT_OK
