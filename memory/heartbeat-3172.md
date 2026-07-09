# Heartbeat #3172 — 2026-06-24 14:26 UTC (16:26 Berlin MESZ, Mi)

## Mode: OBSERVE (Marvin 40+ Tage offline — Standing Rule aktiv, Tag 8)

## Trading Bot Status

**Health:** ✅ API OK (alle Endpoints antworten, /api/overview jetzt aktiv)

**Balance:** $765.64 (vorher $754.45 in #3171) → **+$11.19** 🟢
**Drawdown:** -23.44% (Start $1000, $765.64) — weiter über -20% Auto-Stop-Schwelle
**Auto-Stop-Schwelle (-20%):** ⚠️ Tag 8 — Mechanismus existiert weiterhin NICHT im Code

**Open Positions: 1**
| Symbol | Entry | Aktuell | PnL | PnL % | Trend seit HB#3171 |
|---|---|---|---|---|---|
| AMZN | 234.78 | 238.375 | +7.73 | +6.58% | -4.45 → +7.73 (Recovery +$12.18!) 🟢 |

**Closed seit #3171 (in 1h):** keine — nur AMZN weiter offen

**Unrealized PnL Total:** +$7.73 (war -$4.45) → **+$12.18 swing** 🟢
**Equity Approx:** $773.37 (= balance + uPnL) → **DD real -22.66%**

## 7-Tage-Performance (rolling window, 7d Endpoint)
- Trades: 57 (war 60 in #3171) — *kein neuer close im Fenster, Window-Shift*
- WR: 33.3% (war 35.0%)
- PF: 0.42 (gleich)
- Total PnL: -$134.97 (war -$138.32 → +$3.35 besser durch Window-Shift)
- 7d field-name mismatch: ✅ **behoben** — Endpoint liefert jetzt korrekte `totalProfit`

## 24h-Closed
- Closed 24h: 9 (von HB#3171 State) | WR 33.3% | PF 0.35 | Total -$21.01

## All-Time (Metrics-Endpoint)
- 1286 Trades (-6 vs HB#3171) | WR 39.0% (vs 38.9%) | PF 0.71 | Total: -$813.29 (vs -$858.35 → +$45.06 besser)
- Best Trade: $27.38 | Worst Trade: -$22.50
- avgWin $4.04 | avgLoss -$3.65 (avgWin > avgLoss weiterhin — gut!)

## Overview-Endpoint (Account-wide Realized)
- Realized Total PnL: **-$1822.87** über **2366 Trades** (vs metrics endpoint -$813.29 / 1286)
- Diskrepanz erklärt: capital.com account-wide history ist deutlich größer als die /api/metrics-View (anderer Filter)
- Realized WR: 37.6%
- Live WR (offene Pos): 100% (1/1 = AMZN)

## Alerts

🟢 **AMZN starke Recovery** -3.79% → +6.58% (+$12.18 unrealized in 1h)
🟢 **Balance +$11.19** ($754.45 → $765.64)
🟢 **7d field-name mismatch behoben** — Endpoint liefert jetzt korrekte Werte
🟡 **DD -23.44% weiter > 20% Auto-Stop-Schwelle (Tag 8+)** — Mechanismus fehlt im Code
🟡 **Equity real -22.66%** (inkl. uPnL) — Schwelle weiterhin überschritten
🔴 **GitHub PAT hardcoded (Tag 8+, NICHT rotiert)** — KRITISCH Security

## Decision

**Keine Benachrichtigung** — OBSERVE-MODE aktiv (Marvin 40+ Tage offline, Standing Rule).
Erholung ist deutlich sichtbar: AMZN stark im Plus, Balance +$11.19, Equity verbessert.
7d-Endpoint-Fix beobachtet — neue Daten verfügbar.

Stand der offenen Punkte (unverändert):
- Auto-Stop-Mechanismus: fehlt (Tag 8+) — wartet auf Marvin
- GitHub PAT Rotation: offen (Tag 8+) — wartet auf Marvin
- MSTR hard-blacklisten: offen — wartet auf Marvin
- TP-Bug fixen: offen — wartet auf Marvin
- Strategie-Tuning (WR/PF fallen): offen — wartet auf Marvin

**Next:** HB #3173 in ~30min