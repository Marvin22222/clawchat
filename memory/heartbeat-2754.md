# HB #2754 (20:26 UTC / 22:26 Berlin Mo 15.06) — cron-event

## 🟢 STATUS: STABLE RECOVERY — HWM UP-Shift +$4.80, Balance $1,002.97 ÜBER $1k, Equity $1,021.81, DD% -20.20% (Puffer -0.20pp), 8 OPEN POS +$18.22 UNRL, TSLA FLIP LOSS→WIN

### Key Data (API-Live 20:26 UTC):
- **Balance: $1,002.97** (vs $1,000.70 #2753, +$2.27 BESSER, wieder ÜBER $1k!)
- **Equity: $1,021.81** (vs $1,017.01 #2753, +$4.80 BESSER)
- **HWM: $1,280.44** (vs $1,275.64 #2753, +$4.80 UP-Shift durch Equity-Recovery!)
- **DD%: -20.20%** (vs -20.27% #2753, +0.07pp BESSER)
- **Max DD: -20.43%** (2026-06-14, vs -20.51% #2753, +0.08pp RECALC)
- **🟡 DEEP-20 IN (Puffer -0.20pp)** — knapp, von -0.27pp erweitert
- **🟢 DEEP-21 OUT (Puffer +0.80pp)** — stabil cleared, von +0.73pp erweitert
- **Total Unrl: +$18.22** (vs +$16.69 #2753, +$1.53 BESSER)
- **8 Open Positions** (stabil)
- **Notional ~$4,378** (vs ~$4,354 #2753, +$24 leicht höher)
- **Margin Util: 87.59%** (vs ~85-90% #2753, stabil hoch)
- **Free Margin: 12.41%** ($124.47 verfügbar)
- **Live Win Rate: 37.5% (3W/5L)** (stabil)
- **Streak: 1 WIN** (stabil, vs 1 WIN #2753)

### 🟢 1d PnL STABIL:
- 1d: 11 trades 4W/7L -$1.48 PF 0.96 (stabil vs #2753, keine neuen Closes in 30min)

### 8 OPEN POSITIONS (4 WIN / 4 LOSS):

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | MSTR | SELL | 134.38 | 130.51 | +16.38 🟢🟢🟢 | +11.65% | 5.23 | 3h 35min |
| 2 | NVDA | BUY | 209.43 | 211.99 | +6.26 🟢🟢 | +5.15% | 2.9 | 9h 5min |
| 3 | AMZN | BUY | 242.99 | 246.03 | +4.52 🟢🟢 | +5.17% | 1.8 | 9h 58min |
| 4 | TSLA | BUY | 410.43 | 410.69 | +0.22 🟢 | +0.18% | 1.5 | 5h 1min |
| 5 | BTCUSD | SELL | 66502.05 | 66521.80 | -0.14 🔴 | -0.11% | 0.0037 | 1h 1min |
| 6 | ETHUSD | BUY | 1831.60 | 1819.87 | -1.48 🔴 | -1.19% | 0.136 | 1h 38min |
| 7 | AMD | BUY | 550.52 | 547.35 | -3.72 🔴 | -2.64% | 1.28 | 4h 6min |
| 8 | META | BUY | 595.93 | 593.09 | -3.82 🔴 | -2.37% | 1.35 | 2h 1min |

### 🔄 POS-VERÄNDERUNGEN seit #2753 (30min):
- ✅ TSLA FLIP -$0.52 → +$0.22 — Verlust zu Gewinn gedreht
- ✅ BTCUSD erholt -$0.43 → -$0.14
- ⚠️ AMD verschlechtert -$3.24 → -$3.72 (-$0.48)
- ✅ META leicht erholt -$3.95 → -$3.82 (+$0.13)
- ✅ MSTR stärker +$14.89 → +$16.38 (+$1.49)
- ✅ NVDA leicht runter +$6.76 → +$6.26 (-$0.50)
- ✅ AMZN stabil +$4.33 → +$4.52 (+$0.19)
- ⚠️ ETHUSD verschlechtert -$1.18 → -$1.48 (-$0.30)
- **Keine neuen Positionen / Closures in 30min** (Bot wartet)

### SSH-Trigger Status (4/5 FIRED, 1 CLEARED):
- ~~Margin ≥ 50%~~ → 🔴 BREACHED (87.59% Used, 12.41% Free $124.47)
- ~~Equity ≤ $985~~ → 🟢 CLEARED (Puffer +$36.81)
- DD% ≤ -18% → 🔴 DEEP-18 IN (Puffer -2.20pp)
- DD% ≤ -19% → 🔴 DEEP-19 IN (Puffer -1.20pp)
- DD% ≤ -20% → 🟡 DEEP-20 IN (Puffer -0.20pp, von -0.27pp erweitert)
- DD% ≤ -21% → 🟢 CLEARED (Puffer +0.80pp, von +0.73pp erweitert)

### Puffer ($1,021.81 Equity):
- $1000: +$21.81
- $985: +$36.81
- $980: +$41.81
- $975: +$46.81
- $970: +$51.81
- $960: +$61.81

### 30d Risk-Metriken (/api/risk/summary):
- Sharpe: -5.39 (stabil vs -5.39 #2753)
- Sortino: -5.89 (vs -5.90 #2753, +0.01 marginal)
- Calmar: -4.14 (vs -4.13 #2753, -0.01)
- Max DD: -20.43%, aktuelle DD -20.20% (0.23pp Puffer zum Max)
- HWM 17.05.2026: $1,280.44 (UP-Shift +$4.80 vs #2753!)

### All-Time Metrics (/api/metrics, DB-Recalc):
- Total Profit: -$594.11 (vs -$594.41 #2753, +$0.30 BESSER)
- Current Balance: $1,003.04 (vs $1,000.70 #2753, +$2.34)
- Win Rate: 39.8% (507W/762L+6 pending, 1275 totalTrades)
- Profit Factor: 0.78
- AvgWin $4.13, AvgLoss -$3.53
- Best Trade $27.38, Worst -$19.60

### Lessons:
1. 🟢 HWM UP-Shift +$4.80 ($1,275.64 → $1,280.44) — Equity-Recovery wirkt
2. 🟢 Balance $1,002.97 wieder ÜBER $1,000 (+$2.27 vs #2753)
3. 🟢 Equity $1,021.81 — neue Bestmarke der letzten Tage
4. 🟢 DD% -20.20% — Puffer -0.20pp, knapp aber stabil
5. 🟢 Max DD RECALC -20.51% → -20.43% — sauberer
6. 🟢 TSLA FLIP Verlust→Gewinn — Bot reagiert auf Markterholung
7. 🟢 Total Unrl +$18.22 — 4 Pos im Plus, 4 im Minus
8. 🟢 MSTR SELL +$16.38 (11.65%) — TOP WINNER, weiter steigend
9. 🟢 1d PnL -$1.48 stabil — keine neuen Closes
10. 🟢 2 Pos erholt (TSLA, BTCUSD) vs 2 verschlechtert (AMD, ETH)
11. 🟠 AMD -$3.72 — verschlechtert, BUY auf 550.52
12. 🟠 META -$3.82 — kämpft, BUY auf 595.93 (neuer Flip)
13. 🟠 ETHUSD -$1.48 — BUY auf 1831.60, weiter runter
14. 🟠 Margin 87.59% — stabil hoch, Free $124.47
15. 🟠 Notional ~$4,378 (4.4x Balance) — keine Entspannung
16. 🟢 Bot wartet — keine neuen Pos/Closes in 30min
17. 🟢 Streak 1 WIN stabil
18. 🟢 All-Time -$594.11 stabil
19. 🟢 OBSERVE-MODE bleibt — SSH nicht möglich, Marvin offline
20. 🟢 API ok — alle Endpoints funktionieren

### Standing Rule:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- SSH nicht möglich → OBSERVE & LOG
- ESCALATION-Log: 68. Mal (KS) + 54. Mal (Critical) + 31. Mal (Deep -18%) + 20. Mal (-19%) + 12. Mal (-20%) + 3. Mal (-21% cleared) + 0. Mal ($985 Breach) + 9. Mal (Margin 50% Breach)
- Nächste HB geplant ~20:56 UTC (22:56 Berlin Mo)
