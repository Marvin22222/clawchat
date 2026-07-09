# Heartbeat #3171 — 2026-06-24 13:26 UTC (13:26 Berlin MESZ, Mi)

## Mode: OBSERVE (Marvin 40+ Tage offline — Standing Rule aktiv, Tag 7)

## Trading Bot Status

**Health:** ✅ API OK (200, alle Endpoints antworten)

**Balance:** $754.45 (vorher $757.27) → **-$2.82** 🟡
**Drawdown:** -24.55% (Start $1000) — weiter über -20% Auto-Stop-Schwelle
**Auto-Stop-Schwelle (-20%):** ⚠️ Tag 7 — Mechanismus existiert weiterhin NICHT im Code

**Open Positions: 1** (war 3 vor 1h → 2 Positionen geschlossen!)
| Symbol | Entry | Aktuell | PnL | PnL % | Trend seit HB#3170 |
|---|---|---|---|---|---|
| AMZN | 234.78 | 232.915 | -4.45 | -3.79% | -2.60 → -4.45 (verschlechtert -$1.85) 🔴 |

**Closed seit #3170 (in 1h):**
- ETHUSD close @ 13:03: +$1.82 (war +$3.10 unrealized, mit -$1.28 zu früh close oder SL-Hit)
- BTCUSD close @ 13:06: -$0.11 (war +$0.63 unrealized, mit -$0.74 zu früh close oder SL-Hit)
- Net closes: +$1.71

**Unrealized PnL Total:** -$4.45 (war +$1.13) → **-$5.58** 🔴
**Equity Approx:** $749.91 (= balance - uPnL) → **DD real -25.01%**

## 7-Tage-Performance (rolling window)
- Trades: 60 (von 59, +1 close)
- WR: 35.0% (leicht besser als 35.6%... eigentlich gleich/unverändert schlecht)
- PF: 0.41 (vs 0.42 — minimal besser, weiter katastrophal)
- Total PnL: -$138.32 (vs -$137.56 → -$0.76 schlechter)

## 24h-Closed (rolling window)
- 13 trades (gleich)
- WR: 30.8% (gleich)
- PF: ähnlich katastrophal
- Total PnL: -$36.08 (vs -$45.33 → +$9.25 besser durch Window-Shift)

## All-Time (Metrics-Endpoint)
- 1292 Trades (+3) | WR 38.5% | PF 0.70 | Total: -$858.35 (vs -$820.62 → -$37.73 schlechter!)
- Worst Trade: -$22.50 | Best Trade: +$27.38 (vs +$17.09 vorher — neuer Best!)

## Alerts

🔴 **DD -24.55% > 20% Auto-Stop-Schwelle (Tag 7+)** — Mechanismus fehlt im Code
🔴 **7d WR 35.0% / PF 0.41** — unverändert schlecht
🔴 **GitHub PAT hardcoded (Tag 7+, NICHT rotiert)** — KRITISCH Security
🔴 **AMZN jetzt -3.79%** (war -2.21% vor 1h, -1.85pp schlechter) → letzte offene Position
🔴 **Equity real -25.01%** (inkl. uPnL) → Auto-Stop Schwelle weiter überschritten
🟡 **2 Positionen in 1h geschlossen** — ETHUSD/BTCUSD close (1 win, 1 marginal loss)

## Decision

**Keine Benachrichtigung** — OBSERVE-MODE aktiv (Marvin 40+ Tage offline, Standing Rule).
Verschlechterung ist moderat ($-2.82 in 1h), aber kumulativ jetzt Equity <75% von Start.
ETHUSD/BTCUSD-Closes lassen vermuten: SL greift bei kleiner Bewegung gegen Position.
Strategie-Problem bestätigt: avgWin < avgLoss auch im 7d-Fenster.

Stand der offenen Punkte (unverändert):
- Auto-Stop-Mechanismus: fehlt (Tag 7+) — wartet auf Marvin
- GitHub PAT Rotation: offen (Tag 7+) — wartet auf Marvin
- MSTR hard-blacklisten: offen — wartet auf Marvin
- TP-Bug fixen: offen — wartet auf Marvin
- Strategie-Tuning (WR/PF fallen): offen — wartet auf Marvin

**Next:** HB #3172 in ~30min