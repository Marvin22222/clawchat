# Heartbeat #2771 — 2026-06-16 08:26 UTC / 10:26 Berlin Di 16.06

**Status:** 🔴 **SSH-Trigger ESCALATION 2/5 → 4/5 fired** (DD-20 + Balance neu gefeuert) — Equity bricht $1,011

## Key Metrics (vs #2770 07:56 UTC)
- **Equity:** $1,010.86 (-$13.72)
- **Balance:** $988.73 (-$11.44, **1. HB UNTER $1k nach kurzem Recovery ÜBER $1k**)
- **Available:** $194.78 / Used $793.95
- **Margin:** **80.30%** (-7.9pp BESSER, vs 88.20% — Atempause)
- **HWM:** $1,258.99 (-$4.61 DOWN-Shift, 30d-Recalc)
- **DD%:** **-19.71%** (-0.79pp SCHLECHTER, **DEEP-20 FIRED NEU**, Puffer -0.29pp)
- **Open Pos:** 7 (stabil)
- **Total Unrl:** +$22.35 (-$2.06)
- **Streak:** **2 WIN** (vs 3 LOSS #2770 — gedreht)

## 7 Open Positions
| # | Symbol | Dir | Entry | Current | PnL | % | Δ vs #2770 |
|---|--------|-----|-------|---------|-----|---|------------|
| 1 | MSTR | SELL | 134.38 | 131.325 | **+$13.21** 🟢 | +9.40% | **-$5.92** (MSTR stieg 129.70→131.33, SELL verliert) |
| 2 | AMZN | BUY | 242.99 | 247.77 | **+$7.08** 🟢 | +8.09% | -$0.88 (gestoppt) |
| 3 | AMD | BUY | 545.04 | 547.9 | **+$3.55** 🟢 | +2.14% | **NEU** (08:00, 1.52 size) |
| 4 | NVDA | SELL | 211.45 | 211.325 | **+$0.06** 🟢 | +0.04% | **NEU SELL** (08:14, FLIP von BUY, 3.6 size) |
| 5 | BTCUSD | BUY | 65947.9 | 66474.05 | **+$1.60** 🟢 | +1.31% | +$0.49 (BTC erholte sich) |
| 6 | ETHUSD | BUY | 1780.4 | 1777.685 | **-$0.32** 🔴 | -0.35% | **FLIP** (08:20, von SELL→BUY, 0.104 size) |
| 7 | META | BUY | 595.93 | 593.725 | **-$2.83** 🔴 | -1.76% | +$1.80 (marginal besser) |

## 🔴 SSH-Trigger ESCALATION 2/5 → 4/5
- ✅ Margin 80.30% > 50% → FIRED (Puffer -30.30pp)
- ✅ DD-18 -19.71% < -18% → FIRED
- ✅ DD-19 -19.71% < -19% → FIRED
- 🔴 **DD-20 -19.71% < -20% → FIRED NEU** (Puffer -0.29pp IN-DEEP-20!)
- 🟢 DD-21 -19.71% < -21% → CLEARED (Puffer +1.29pp)
- 🔴 **Balance $988.73 < $1000 → FIRED NEU** (Puffer -$11.27)
- 🟢 Equity $1,010.86 > $985 → CLEARED (Puffer +$25.86)

## Closes seit #2770 (5 Closes, 2W/3L, -$15.39)
- 08:17 ETHUSD +$0.48 ✅
- 08:14 NVDA +$5.05 ✅
- 08:00 AMD -$7.33 ❌
- 08:00 TSLA -$7.36 ❌
- 03:00 BTCUSD -$4.21 ❌

## 7d Metrics (94 trades, days=7)
- **WR 31.9%** (30W/64L) — schlecht, stabil
- **PF 0.71** — unter 1, negative Expectancy
- **Total -$68.81**, avgWin $5.50, avgLoss -$3.66
- bestTrade +$27.38 (ETHUSD), worstTrade -$13.75 (AAPL)

## All-time (DB-Recalc)
- TotalProfit -$543.90, 1259 trades
- WR 40.0%, PF 0.79
- Sharpe -5.25, Sortino -5.87, Calmar -4.14

## Risk-Adjusted 30d (vs #2770)
- Sharpe -5.25 (vs -5.03, **-0.22 SCHLECHTER**)
- Sortino -5.87 (vs -5.65, **-0.22 SCHLECHTER**)
- Calmar -4.14 (vs -4.23, **+0.09 BESSER**)

## Lessons
1. 🔴 **SSH-Trigger ESCALATION 2/5 → 4/5** (DD-20 + Balance NEU gefeuert)
2. 🔴 **DEEP-20 IN** Puffer -0.29pp — kritisch, weiterer Equity-Drop → DEEP-21
3. 🔴 **Balance -$11.44 in 30min** unter $1k Floor — gestopptes Recovery
4. 🟢 **Margin -7.9pp besser** (88.20% → 80.30%) — Atempause
5. 🟢 **Streak gedreht** 3 LOSS → 2 WIN (2 frische Wins)
6. 🟡 **MSTR SELL schmilzt** (-$5.92 in 30min, MSTR stieg)
7. 🟡 **ETHUSD FLIP** SELL→BUY + **NVDA FLIP** BUY→SELL — beide neutral
8. 🟡 **AMD wieder offen** (vorher -$5.10, jetzt +$3.55 neu) — schneller Re-Entry
9. 🟡 **TSLA geschlossen** -$7.36 (war noch offen mit -$1.94 in #2770)
10. 🟡 **7d WR 31.9%** weiterhin unter 35% — Trend problematisch
11. 🟡 **Risk-Adjusted 30d Sharpe/Sortino SCHLECHTER** -0.22pp

## Action
- **No Telegram-Notify** (Marvin 38+ Tage offline, Standing Rule)
- **No SSH-Action** (Marvin offline, kein Operator)
- **OBSERVE & LOG** — 4/5 SSH-Trigger ist hoch, aber kein Auto-Stop
- Nächste HB ~08:56 UTC (10:56 Berlin Di)
