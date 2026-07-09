# Heartbeat #3329 — 2026-06-28 20:26 UTC (22:26 Berlin So)

**Mode:** OBSERVE-MODE — kein User-Notify (Marvin 40+ Tage offline, So Abend)

## API-Snapshot (alle 200 OK)

| Endpoint | Status | Wert | Δ vs #3328 (19:56) |
|---|---|---|---|
| `/api/health` | 200 (99ms) | ok | stabil |
| `/api/trades` | 200 (236ms) | count:0, hasSession:true | stabil FLAT |
| `/api/balance` | 200 (213ms) | **$773.35** | stabil ✅ |
| `/api/metrics` | 200 (3006ms slow) | 1265 trades, WR 39.7%, PF **0.78**, totalProfit **-$596.04** | ⚠️ PF 0.79→0.78, totalProfit -$18.83 |
| `/api/closed-trades?days=7` | 200 (363ms) | 43, PF 0.48, -$92.15 | ✅ stabil |
| `/api/closed-trades?days=1` | 200 (197ms) | **0 trades** | ✅ bestätigt kein realer Trade |

## Counter-Drift (capital.com Reaggregation)

| Feld | #3328 (19:56) | #3329 (20:26) | Δ 30min |
|---|---|---|---|
| totalTrades | 1265 | 1265 | 0 |
| winningTrades | 502 | 502 | 0 |
| losingTrades | 758 | 758 | 0 |
| winRate | 39.7% | 39.7% | 0 |
| profitFactor | 0.79 | **0.78** | -0.01 |
| totalProfit | -$577.21 | **-$596.04** | **-$18.83** |
| avgWin | $4.34 | $4.33 | -$0.01 |
| avgLoss | -$3.64 | -$3.66 | -$0.02 |

- **closed-7d UNVERÄNDERT** (43 trades, PF 0.48, -$92.15) → innerhalb 7d Rolling keine Drift
- **closed-1d = 0** → KEIN realer Trade
- **Balance stabil $773.35** → Realität unverändert
- Pattern: capital.com passt persistenten Counter an (Settlement-Adjust/Dedupe historischer Trades) — kein realer Trade, nur Counter-Reaggregation

## Money-Risk: 🟢 KEIN

- Bot FLAT **77h+** (letzter Close AMZN 24.06 15:14 UTC)
- So Abend Berlin 22:26 → Märkte geschlossen, keine Trigger
- Mo 29.06 14:30 UTC = US-Markt-Open = **~18h entfernt**
- Auto-Stop HARD fehlt weiterhin → KRITISCH bei Markt-Open

## Standing Rule
Marvin 40+ Tage offline + So Abend → OBSERVE-MODE PFLICHT, kein Notify.

## 7 Prio bei User-Return (unverändert)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **dringend vor Mo 29.06 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06)
4. 🚨 capital.com counter-drift analysieren (Reaggregation, mehrtägig beobachtet)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)