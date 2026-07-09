# Heartbeat #3169 — 2026-06-24 11:57 UTC

## Mode: OBSERVE (Marvin 40+ Tage offline — Standing Rule aktiv, Tag 7)

## Trading Bot Status

**Health:** ✅ API OK (200, alle Endpoints antworten)

**Balance:** $757.83 (vorher $754.09) → **+$3.74** ✅
**Drawdown:** -24.22% (Start $1000)
**Auto-Stop-Schwelle (-20%):** ⚠️ Tag 7 — Mechanismus existiert weiterhin NICHT im Code

**Open Positions: 3** (alle BUY, alle vom 23.06.)
| Symbol | Entry | Aktuell | PnL | PnL % | Trend seit HB#3168 |
|---|---|---|---|---|---|
| AMZN | 234.78 | 233.875 | -2.38 | -2.03% | -3.59 → -2.38 (verbessert) |
| ETHUSD | 1648.93 | 1676.095 | +3.34 | +2.81% | +0.67 → +3.34 (verbessert) |
| BTCUSD | 62273.50 | 62817.50 | +0.82 | +1.46% | -0.03 → +0.82 (verbessert) |

**Unrealized PnL Total:** +$1.78 (vorher -$2.95) → **+$4.73 Swing** ✅

## 7-Tage-Performance
- Trades: 60-61
- WR: 35.0-36.1% 🔴
- PF: 0.41-0.42 🔴
- Total PnL: -$138 bis -$139 🔴
- Avg Win: $4.65 | Avg Loss: -$6.08 (Loss > Win → asymmetric downside)

## 24h-Closed
- 13 Trades (rolling window shift, keine echten neuen Closes)
- WR: 30.8% | PF: 0.27 | PnL: -$45.33

## All-Time (Metrics-Endpoint)
- 1289 Trades | WR 38.3% | PF 0.71 | Total: -$820.62
- Worst Trade: -$22.50 | Best Trade: $27.38

## Alerts

🔴 **DD -24.22% > 20% Auto-Stop-Schwelle (Tag 7)** — Mechanismus fehlt im Code
🔴 **7d WR 36.1% / PF 0.42** — unverändert schlecht
🔴 **GitHub PAT hardcoded (Tag 7, NICHT rotiert)** — KRITISCH Security
🟢 **Open Positions verbessert** — alle 3 im Plus-Trend, Unrealized PnL gedreht
🟢 **Balance +$3.74** seit letztem HB

## Decision

**Keine Benachrichtigung** — OBSERVE-MODE aktiv, keine kritische Verschlechterung.
Im Gegenteil: alle offenen Positions haben sich verbessert, Unrealized PnL ist positiv.

Stand der offenen Punkte:
- Auto-Stop-Mechanismus: fehlt (Tag 7) — wartet auf Marvin
- GitHub PAT Rotation: offen (Tag 7) — wartet auf Marvin
- Strategie-Tuning: wartet auf Marvin

**Next:** HB #3170 in ~30min