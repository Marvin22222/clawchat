# Heartbeat #2758 — 2026-06-15 22:56 UTC (00:56 Berlin Di 16.06)

## 🟡 STATUS: YELLOW — STABILISIERUNG, Equity $1,016.79 (+$8.70), Balance $998.38 4. HB UNTER $1k, Margin 80.85%, DD% -20.04% DEEP-20 knapp IN, 7 OPEN POS +$18.42, SSH-Trigger 4/5

### Account & Risk (/api/risk/summary, /api/balance):
- **Equity: $1,016.79** (vs $1,008.09 #2757, **+$8.70 BESSER, BESTE seit Tagen!**)
- **Balance: $998.38** (vs $994.03 #2757, **+$4.35 BESSER, ABER 4. HB in Folge UNTER $1k FLOOR!**)
- **Available: $191.14** (vs $187.03 #2757, +$4.11 marginal)
- **Used: $807.24** (vs $807.00 #2757, +$0.24 stabil)
- **🔴 Margin 80.85%** (vs 81.18% #2757, -0.33pp marginal BESSER, BREACHED bleibt)
- **Free Margin: 19.15%**
- **HWM: $1,271.65** (vs $1,262.95 #2757, **+$8.70 UP-Shift durch 30d-Recalc**, 30d-Window Max)
- **🔴 DD%: -20.04%** (vs -20.18% #2757, **+0.14pp marginal BESSER, DEEP-20 knapp IN!**)
- **Max DD: -20.04%** (vs -20.18% #2757, +0.14pp)
- **Puffer DEEP-21: +0.96pp** (vs +0.82pp #2757, +0.14pp)

### SSH-Trigger (5 total):
- **🔴 Margin >50%? JA** (80.85%) — **FIRED**
- **🔴 Balance <$1000? JA** ($998.38) — **FIRED** (4. HB in Folge!)
- **🔴 DD% >-18%? JA** (-20.04%) — **FIRED**
- **🔴 DD% >-19%? JA** (-20.04%) — **FIRED**
- **🔴 DD% >-20%? JA** (-20.04%) — **FIRED** (knapp, Puffer -0.04pp)
- **🟢 DD% >-21%? NEIN** (-20.04%) — CLEARED
- **🟢 Equity <$1000? NEIN** ($1,016.79) — CLEARED
- **🟢 Equity <$985? NEIN** — CLEARED

**SSH-Trigger Count: 4/5 FIRED** (stabil vs #2757)

### Open Positions (7, stabil):
1. **AMZN BUY 1.8** @242.99 → $248.25, **+$8.03** (vs +$7.58 #2757, +$0.45) 🟢🟢
2. **TSLA BUY 1.5** @410.43 → $408.835, **-$2.15** (vs -$2.41 #2757, +$0.26) 🟡
3. **NVDA BUY 2.9** @209.43 → $211.62, **+$5.30** (vs +$4.86 #2757, +$0.44) 🟢🟢
4. **BTCUSD BUY 0.005** @66604.5 → $66170.35, **-$1.98** (vs -$2.36 #2757, +$0.38) 🟡
5. **AMD BUY 1.28** @550.52 → $545.44, **-$5.73** (vs -$7.20 #2757, **+$1.47 BESSER! AMD crasht nicht weiter**) 🔴
6. **MSTR SELL 5.23** @134.38 → $129.965, **+$19.18** (vs +$19.10 #2757, +$0.08 stabil) 🟢🟢🟢 TOP WINNER
7. **META BUY 1.35** @595.93 → $592.805, **-$4.00** (vs -$4.64 #2757, +$0.64) 🟡

**Total Unrl: +$18.42** (vs +$14.93 #2757, **+$3.49 BESSER!**) — API bestätigt $18.42
**4 Pos im Minus** (TSLA, BTCUSD, AMD, META) — vs 5/7 #2757
**3 Pos im Plus** (AMZN, NVDA, MSTR) — TOP-Winner MSTR stabil

### 1d Metrics (/api/closed-trades?days=1):
- 12 trades, 4W/8L (33.3% WR)
- **Total: -$0.26, PF 0.99** (vs -$0.26 #2757, stabil!)
- Best: $27.38 (ETHUSD), Worst: -$10.71 (MSTR)
- avgWin $8.03, avgLoss -$4.05
- Letzter Close: **ETHUSD -$2.96 @22:19:15** (Martingale weg, bereits in #2757)

### All-Time Metrics (/api/metrics):
- **Total Profit: -$590.67** (vs -$587.17 #2757, -$3.50 marginal)
- Win Rate: 39.5% (497W/755L = 1252)
- Profit Factor: 0.78
- AvgWin $4.15, AvgLoss -$3.52
- Best Trade: $27.38 (ETHUSD), Worst: -$19.60
- **Total Trades: 1258**

### Risk-Adjusted (30d):
- Sharpe: **-5.31** (vs -5.13 #2757, **-0.18 VERSCHLECHTERT**)
- Sortino: **-5.82** (vs -5.64 #2757, **-0.18 VERSCHLECHTERT**)
- Calmar: **-4.20** (vs -4.20 #2757, stabil)
- StdDevDaily: 2.18%
- DownsideDev: 1.99%

### RiskPerTrade:
- Avg: 0.41% | Max: 2.74%
- Buckets: <0.5% (294), 0.5-1% (70), 1-2% (38), >2% (4)

### Streaks:
- **Current: 2 LOSS** (vs 1 LOSS #2757 — ETHUSD close -$2.96 verlängert)
- Best Win Streak: 5
- Worst Loss Streak: 16

### 30d Drawdown-Serie (HWM $1,271.65, DB-RECALC):
- 2026-05-17: $1,271.65 (HWM Peak) → DD 0.00%
- 2026-05-22: $1,135.18 → DD -10.73%
- 2026-05-28: $1,231.85 → DD -3.13%
- 2026-06-08: $1,074.98 → DD -15.47%
- 2026-06-12: $1,026.75 → DD -19.26%
- 2026-06-14: $1,017.05 → DD -20.02%
- **2026-06-15: $1,016.79 → DD -20.04%** (heute)

### Equity Buffer:
- 🟢 $1000 Puffer (Equity): **+$16.79** (vs +$8.09 #2757, **+$8.70 BESSER**)
- 🟢 $985 Puffer: +$31.79 (vs +$23.09 #2757, +$8.70)
- 🟢 $980 Puffer: +$36.79
- 🟢 $975 Puffer: +$41.79
- 🔴 **Balance $998.38 — UNTER $1000 Floor, 4. HB in Folge!**

### API Health:
- ✅ /api/health → ok
- ✅ /api/trades → 7 open
- ✅ /api/balance → ok
- ✅ /api/overview → ok
- ✅ /api/risk/summary → ok
- ✅ /api/metrics → ok
- ✅ /api/closed-trades?days=1 → ok

### Lessons:
1. 🟢 **Equity +$8.70 BESSER** auf $1,016.79 (beste seit Tagen!) durch Markt-Erholung
2. 🟢 **Total Unrl +$3.49** auf $18.42 (MSTR stabil +$19.18, AMZN+NVDA+AMD+META alle besser)
3. 🟢 **AMD Recovery** -$1.47 (crasht nicht weiter, $547.33 → $545.44)
4. 🟢 **4 Pos im Minus** (vs 5 #2757) — Verlustseite reduziert
5. 🟢 **MSTR SELL +$19.18 stabil** — TOP WINNER, hält Position seit 16:20
6. 🟢 **DEEP-20 Puffer -0.04pp** (knapp IN, könnte nächste HB wieder OUT sein)
7. 🟢 **HWM UP-Shift +$8.70** auf $1,271.65 (30d-Recalc)
8. 🟢 **Risk-Adjusted leicht schlechter** (Sharpe/Sortino -0.18) — DD% tiefer
9. 🟡 **Balance 4. HB in Folge UNTER $1k** ($998.38) — kritische Serie
10. 🟡 **Margin 80.85%** BREACHED (-0.33pp marginal BESSER)
11. 🟡 **DD% -20.04%** DEEP-20 knapp IN (Puffer -0.04pp)
12. 🟡 **Streak 2 LOSS** (1 → 2 durch ETH Close -$2.96)
13. 🟡 **TotalProfit -$590.67** (-$3.50 marginal tiefer durch ETH Close)
14. 🟡 **META BUY FLIP** verliert weiter (-$4.00 vs -$4.64 = +$0.64, aber immer noch neg)
15. 🟡 **BTCUSD BUY** -$1.98 (BTC fällt $66,442 → $66,170)
16. 🟡 **TSLA BUY** -$2.15 (TW-Recovery: $410.43 → $408.835)
17. 🟢 **Notional ~$4,439 stabil**
18. 🟢 **API ok** — alle Endpoints funktionieren
19. 🟢 **Standing Rule** — Marvin 38+ Tage offline, KEIN Telegram-Notify

### Standing Rule:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- SSH nicht möglich → OBSERVE & LOG
- ESCALATION-Log: 72. Mal (KS) + 58. Mal (Critical) + 35. Mal (Deep -18%) + 24. Mal (-19%) + **16. Mal (-20%)** + 4. Mal (-20% cleared) + 3. Mal (-21% cleared) + 0. Mal ($985 Breach) + 13. Mal (Margin 50% Breach) + **4. Mal (Balance <$1k)**
- Nächste HB geplant ~23:26 UTC (01:26 Berlin Di)
