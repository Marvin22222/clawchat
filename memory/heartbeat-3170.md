# Heartbeat #3170 — 2026-06-24 12:27 UTC (approx)

## Mode: OBSERVE (Marvin 40+ Tage offline — Standing Rule aktiv, Tag 7)

## Trading Bot Status

**Health:** ✅ API OK (200, alle Endpoints antworten)

**Balance:** $757.27 (vorher $757.83) → **-$0.56** 🟡
**Drawdown:** -24.27% (Start $1000) — weiter über -20% Auto-Stop-Schwelle
**Auto-Stop-Schwelle (-20%):** ⚠️ Tag 7 — Mechanismus existiert weiterhin NICHT im Code

**Open Positions: 3** (alle BUY, alle vom 23.06.)
| Symbol | Entry | Aktuell | PnL | PnL % | Trend seit HB#3169 |
|---|---|---|---|---|---|
| AMZN | 234.78 | 233.71 | -2.60 | -2.21% | -2.38 → -2.60 (verschlechtert -0.22) |
| ETHUSD | 1648.93 | 1674.225 | +3.10 | +2.61% | +3.34 → +3.10 (verschlechtert -0.24) |
| BTCUSD | 62273.50 | 62698.00 | +0.63 | +1.12% | +0.82 → +0.63 (verschlechtert -0.19) |

**Unrealized PnL Total:** +$1.13 (vorher +$1.78) → **-$0.65** 🟡

## 7-Tage-Performance (rolling window)
- Trades: 59 (von 60 → 59, alter Trade raus aus window)
- WR: 35.6% 🔴 (leicht besser als 35.0%)
- PF: 0.42 🔴 (gleich)
- Total PnL: -$137.56 🔴 (leicht besser als -$139.52)
- Avg Win: $4.65 | Avg Loss: -$6.19 (asymmetric downside bleibt)

## 24h-Closed
- Keine echten neuen Closes — rolling window shift
- Letzter Close-Block 18:42 (HB #3169): NVDA -$4.27, TSLA -$5.04, AMD +$7.73, MSTR -$10.11

## All-Time (Metrics-Endpoint)
- 1289 Trades | WR 38.3% | PF 0.71 | Total: -$820.62
- Worst Trade: -$22.50 | Best Trade: +$17.09

## Alerts

🔴 **DD -24.27% > 20% Auto-Stop-Schwelle (Tag 7)** — Mechanismus fehlt im Code
🔴 **7d WR 35.6% / PF 0.42** — unverändert schlecht (Marginal-Verbesserung)
🔴 **GitHub PAT hardcoded (Tag 7, NICHT rotiert)** — KRITISCH Security
🟡 **Open Positions leicht verschlechtert** — alle 3 im Minus-Trend (~$0.65)
🟡 **Balance -$0.56** seit letztem HB

## Decision

**Keine Benachrichtigung** — OBSERVE-MODE aktiv (Marvin 40+ Tage offline, Standing Rule).
Verschlechterung ist marginal ($1.21 total movement), keine kritische Eskalation.
Markt-Bewegung war in den letzten 30min gegen die BUY-Positionen gerichtet.

Stand der offenen Punkte (unverändert):
- Auto-Stop-Mechanismus: fehlt (Tag 7) — wartet auf Marvin
- GitHub PAT Rotation: offen (Tag 7) — wartet auf Marvin
- Strategie-Tuning: wartet auf Marvin

**Next:** HB #3171 in ~30min