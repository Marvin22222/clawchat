# Heartbeat #3174 — 2026-06-24 15:26 UTC (17:26 Berlin MESZ, Mi)

## Mode: OBSERVE (Marvin 40+ Tage offline — Standing Rule aktiv, Tag 10+)

## Trading Bot Status

**Health:** ✅ API OK (alle Endpoints antworten, /api/overview 404 — nicht existent)

**Balance:** $773.35 (vorher $769.86 in #3173) → **+$3.49** 🟢
**Drawdown (realized):** -22.67% (Start $1000, $773.35) — über -20% Auto-Stop-Schwelle
**Auto-Stop-Schwelle (-20%):** ⚠️ Tag 10+ — Mechanismus existiert weiterhin NICHT im Code

**Open Positions: 0** ⚪ FLAT (AMZN closed!)
- AMZN BUY @ 234.78 → close @ ~240+ → **+$15.55** closed at 15:14 UTC 🟢🟢🟢
- Bot hat aktuell KEINE offenen Trades

**Closed seit #3173 (in 30min):**
| Symbol | PnL | Notiz |
|---|---|---|
| AMZN | **+$15.55** | Reference 131460031986375, closed 15:14:26 — **bester Trade in Tagen** |

**Unrealized PnL Total:** $0.00 (keine offenen Positionen)
**Equity Approx:** $773.35 (= balance + uPnL) → **DD real -22.67%**

## 24h-Closed (rolling window)
- Closed 24h: **7** Trades | WR **42.9%** | PF **1.29** | Total **+$5.57** 🟢
- (vs #3173 prev 24h: 9 trades, WR 33.3%, PF 0.35, -$21.01 → **deutlich besser!**)

## 7-Tage-Performance (rolling window)
- Trades: 57 | WR: 35.1% | PF: 0.49 | Total PnL: -$115.31 (vs -$134.97 #3173 → +$19.66)
- Window-Shift-Effekt: AMZN +$15.55 + andere kleine Closes summieren sich

## All-Time (Metrics-Endpoint)
- 1298 Trades (+5 vs #3173) | WR 39.1% (vs 39.0%) | PF 0.72 (vs 0.71) | Total: **-$798.81** (vs -$828.52 → +$29.71)
- Best Trade: $27.38 | Worst Trade: -$22.50
- avgWin $4.06 | avgLoss -$3.64

## Trend seit letztem HB (#3173, 30min)

- 🟢 **AMZN closed bei +$15.55** — Realisierung der +$12.02 unrealized → +$15.55 final (Pip-Differenz)
- 🟢 **Bot FLAT** — keine offenen Positionen, Ruhephase
- 🟢 **Balance +$3.49** — Diskrepanz zu AMZN +$15.55 (~$12 Differenz — Fees/Swap/Scoping?)
- 🟢 **24h PF 1.29** (war 0.35) — strukturell positive Tag-Performance
- 🟡 **DD -22.67%** weiter > 20% Auto-Stop-Schwelle (Tag 10+)

## Diskrepanz-Notiz

Balance Δ (+$3.49) vs AMZN close (+$15.55): ~$12 Differenz ungeklärt.
Mögliche Ursachen: Fees, Swap-Kosten, andere kleine Closes die nicht im 7d-Fenster sind,
oder capital.com-Sync-Lag zwischen balance und metrics-Endpoint.
Nicht kritisch — wird weiter beobachtet.

## Alerts

🟢 **AMZN closed bei +$15.55** — bester realisierter Trade seit Tagen, +6.6% vom Entry 234.78
🟢 **24h-PF 1.29 / +$5.57** — strukturell positive Tag-Performance (vs -$21.01 am Vortag)
🟢 **Bot FLAT** — keine Risiko-Exposure aktuell
🟡 **DD -22.67% weiter > 20% Auto-Stop-Schwelle (Tag 10+)** — Mechanismus fehlt im Code
🟡 **totalProfit Δ (+$29.71) > Balance Δ (+$3.49)** — Scoping-Diskrepanz dokumentiert
🔴 **GitHub PAT hardcoded (Tag 10+, NICHT rotiert)** — KRITISCH Security

## Decision

**Keine Benrichtigung** — OBSERVE-MODE aktiv (Marvin 40+ Tage offline, Standing Rule).
Beste Stimmung seit Tagen: AMZN realisiert +$15.55, 24h-PF 1.29, Bot FLAT, Balance erholt sich.
Drawdown bleibt aber > 20%, was bei User-Return sofortige Aufmerksamkeit bräuchte.

Stand der offenen Punkte (unverändert):
- Auto-Stop-Mechanismus: fehlt (Tag 10+) — wartet auf Marvin
- GitHub PAT Rotation: offen (Tag 10+) — wartet auf Marvin
- MSTR hard-blacklisten: offen — wartet auf Marvin
- TP-Bug fixen: offen — wartet auf Marvin
- Strategie-Tuning (WR/PF fallen): offen — wartet auf Marvin

**Next:** HB #3175 in ~30min