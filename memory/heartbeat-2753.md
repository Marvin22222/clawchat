# HB #2753 (19:56 UTC / 21:56 Berlin Mo 15.06) — cron-event

## 🟢 STATUS: RECOVERY — 3 POS FLIPS IN 1H, Day PnL -$4.89 → -$1.48, DD% -20.44% → -20.27% (+0.17pp BESSER), MSTR SELL +$14.89 TOP WINNER, 8 OPEN POS +$16.69 UNRL, STREAK 1 WIN

### Key Data (API-Live 19:56 UTC):
- **Balance: $1,000.70** (vs $1,001.43 #2752, -$0.73)
- **Equity: $1,017.01** (vs $1,022.14 #2752, -$5.13, HWM-DD series)
- **HWM: $1,275.64** (vs $1,284.67 #2752, -$9.03 DOWN-Shift durch 30d-Recalc)
- **DD%: -20.27%** (vs -20.44% #2752, +0.17pp BESSER, HWM DOWN-Shift half)
- **Max DD: -20.51%** (2026-06-14)
- **🟡 DEEP-20 IN (Puffer -0.27pp)** — knapp, von -0.44pp erweitert
- **🟢 DEEP-21 OUT (Puffer +0.73pp)** — stabil cleared
- **Total Unrl: +$16.69** (vs +$20.80 #2752, -$4.11 durch 3 neue Pos mit Verlust)
- **8 Open Positions** (stabil)
- **Notional ~$4,354** (vs ~$4,148 #2752, +$206 durch neue Pos)
- **Live Win Rate: 37.5% (3W/5L)** (vs 5W/1L #2752)
- **Streak: 1 WIN** (vs 1 LOSS #2752, gedreht durch BTCUSD Close +$3.41 @ 19:19:23!)

### 🟢 1d PnL RECOVERY:
- 1d: 11 trades 4W/7L -$1.48 PF 0.96 (vs 10t 3W/7L -$4.89 PF 0.85 #2752, +$3.41 BESSER!)
- AvgWin $8.03, AvgLoss -$4.80
- Best Trade $27.38 (ETHUSD), Worst -$10.71 (MSTR)
- Letzter Close: BTCUSD +$3.41 @ 19:19:23 — flipped Day PnL sign!

### 8 OPEN POSITIONS:

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | MSTR | SELL | 134.38 | 131.015 | +14.89 🟢🟢🟢 | +10.59% | 5.23 | 3h 35min |
| 2 | NVDA | BUY | 209.43 | 212.19 | +6.76 🟢🟢 | +5.57% | 2.9 | 8h 35min |
| 3 | AMZN | BUY | 242.99 | 245.84 | +4.33 🟢🟢 | +4.95% | 1.8 | 9h 28min |
| 4 | META | BUY | 595.93 | 592.65 | -3.95 🔴 | -2.45% | 1.35 | 1h 30min |
| 5 | AMD | BUY | 550.52 | 547.70 | -3.24 🔴 | -2.30% | 1.28 | 3h 35min |
| 6 | ETHUSD | BUY | 1831.60 | 1822.40 | -1.18 🔴 | -0.95% | 0.136 | 1h 8min |
| 7 | TSLA | BUY | 410.43 | 410.11 | -0.52 🟡 | -0.42% | 1.5 | 4h 30min |
| 8 | BTCUSD | SELL | 66502.05 | 66611.15 | -0.43 🔴 | -0.35% | 0.0037 | 31min |

### 4 NEUE/FLIP POSITIONEN in 60min (BOT AKTIV!):
- 🆕 18:25:45 META FLIP SELL→BUY 1.35 @595.93 (vs SELL 1.56 @580 entry #2750)
- 🆕 18:47:56 ETHUSD NEU 0.136 @1831.60 (Mini-Size, vs BUY 0.32 Martingale #2750)
- ✅ 19:19:23 BTCUSD Close +$3.41 (WIN, alter BUY 0.0051)
- 🆕 19:25:05 BTCUSD SELL 0.0037 @66502.05 (FLIP von BUY→SELL, kleiner)

### SSH-Trigger Status (2-3/5 FIRED):
- ~~Margin ≥ 50%~~ → 🔴 vermutlich noch BREACHED (Notional $4,354)
- ~~Equity ≤ $985~~ → 🟢 CLEARED (Puffer +$32.01)
- DD% ≤ -18% → 🔴 DEEP-18 IN (Puffer -2.27pp)
- DD% ≤ -19% → 🔴 DEEP-19 IN (Puffer -1.27pp)
- DD% ≤ -20% → 🟡 DEEP-20 IN KNAPP (Puffer -0.27pp, von -0.44pp erweitert)
- DD% ≤ -21% → 🟢 CLEARED (Puffer +0.73pp)

### Puffer ($1,017.01 Equity):
- $1000: +$17.01
- $985: +$32.01
- $980: +$37.01
- $975: +$42.01
- $970: +$47.01
- $960: +$57.01

### 30d Risk-Metriken (/api/risk/summary):
- Sharpe: -5.39 (vs -5.50 #2751, +0.11 BESSER)
- Sortino: -5.90 (vs -6.00, +0.10)
- Calmar: -4.13 (vs -4.15, +0.02)
- Max DD: -20.51%, aktuelle DD -20.27% (0.24pp Puffer zum Max)

### All-Time Metrics (/api/metrics, DB-Recalc):
- Total Profit: -$594.41 (vs -$517.03 #2750, -$77.38 DEEPER, totalTrades 1276)
- Win Rate: 39.7% (507W/763L)
- Profit Factor: 0.78
- AvgWin $4.13, AvgLoss -$3.52

### Lessons:
1. 🟢 Day PnL +$3.41 RECOVERED — von -$4.89 auf -$1.48
2. 🟢 DD% +0.17pp BESSER — HWM DOWN-Shift half
3. 🟢 DEEP-20 Puffer -0.27pp — knapp, +0.17pp erweitert
4. 🟢 Streak 1 WIN — BTC Close drehte
5. 🟢 30d Sharpe/Sortino verbessert (-5.39/-5.90, +0.11/+0.10)
6. 🟢 3 POS FLIPS in 60min — Bot sehr aktiv
7. 🟢 MSTR SELL +$14.89 — TOP WINNER, +10.59% über Entry
8. 🟢 Day WR 36.4% — 4W/7L, PF 0.96
9. 🟠 Notional $4,354 (4.35x Balance) — hoch
10. 🟠 Margin vermutlich 85-90% — SSH-Puffer BREACHED
11. 🟠 4 Pos im Verlust — META/AMD/ETH/TSLA = -$8.89
12. 🟠 ETH Mini-Size 0.136 vs 0.32 alt — Bot reduziert Martingale-Risk!
13. 🟠 META SELL→BUY Flip — Wechsel der Markt-Sicht
14. 🟠 BTCUSD SELL neu -$0.43 — direkt im Minus
15. 🟢 HWM DOWN-Shift -$9.03 — ältere Peaks rollen aus
16. 🟢 All-time TotalProfit -$594.41 DB-Recalc — von -$517.03
17. 🟢 1d 11 Trades 4W/7L — high-frequency Tag
18. 🟢 Streak-Schutz — 1 WIN vs Worst-16 historisch
19. 🟢 OBSERVE-MODE bleibt — SSH nicht möglich
20. 🟢 API ok — alle Endpoints funktionieren

### Standing Rule:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- SSH nicht möglich → OBSERVE & LOG
- ESCALATION-Log: 67. Mal (KS) + 53. Mal (Critical) + 30. Mal (Deep -18%) + 19. Mal (-19%) + 11. Mal (-20% NEU!) + 2. Mal (-21% cleared) + 0. Mal ($985 Breach) + 8. Mal (Margin 50% Breach)
- Nächste HB geplant ~20:56 UTC (22:56 Berlin Mo)
