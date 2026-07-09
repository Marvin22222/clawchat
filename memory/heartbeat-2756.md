# HB #2756 (21:26 UTC / 23:26 Berlin Mo 15.06) — cron-event

## 🟡 STATUS: SSH-TRIGGER 5/5 → 4/5 REDUZIERT (DEEP-20 OUT!), ABER BALANCE 2. HB IN FOLGE UNTER $1k + MARGIN KRITISCH 91.67% (+4.08pp)

### Key Data (API-Live 21:26 UTC):
- **Balance: $998.82** (vs $999.95 #2755, **-$1.13 SCHLECHTER, 2. HB in Folge UNTER $1k!**)
- **Equity: $1,014.71** (vs $1,016.25 #2755, **-$1.54 marginal SCHLECHTER**)
- **HWM: $1,263.02** (vs $1,280.44 #2755, **-$17.42 MEGA DOWN-Shift, 30d-Window Recalc**)
- **DD%: -19.66%** (vs -20.63% #2755, **+0.97pp BESSER durch HWM DOWN-Shift**)
- **🟢 DEEP-20 OUT! (Puffer +0.34pp ÜBER -20%!)** — war IN #2755
- **🟢 DEEP-21 OUT (Puffer +1.34pp)** — erweitert von +0.37pp
- **🔴 Margin: 91.67%** (vs 87.59% #2755, **+4.08pp KRITISCH!**)
- **🔴 Available: $83.17** (vs $124.47 #2755, **-$41.30 SCHLECHTER**)
- **🟠 Used: $915.65** (vs $878.50 #2755, **+$37.15 GRÖSSER**)
- **🔴 Balance Trigger FIRED 2. HB in Folge** ($998.82 ≤ $1000)
- **Total Unrl: +$15.83** (vs +$16.30 #2755, -$0.47 marginal)
- **8 Open Positions** (stabil)
- **Notional ~$4,439** (vs ~$4,378 #2755, +$61)
- **Live Win Rate: 37.5% (3W/5L)** (stabil)

### 1d PnL (stabil, keine neuen Closes):
- **12 closed trades**: 4W/8L, **-$1.79 PF 0.95** (vs 12/4/8/-$1.79/PF 0.95 #2755)
- Letzter Close: BTCUSD -$0.31 @ 20:30:25 (war schon in #2755 erfasst)
- **Streak: 1 LOSS** (war 1 WIN #2755 — BTC -$0.31 close dominiert jetzt)

### 8 OPEN POSITIONS (3 WIN / 5 LOSS):

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | **MSTR** | **SELL** | 134.38 | 130.955 | **+$14.62** 🟢🟢🟢 | **+10.40%** | 5.23 | 4h 35min |
| 2 | **NVDA** | **BUY** | 209.43 | 212.185 | **+$6.70** 🟢🟢 | **+5.52%** | 2.9 | 10h 5min |
| 3 | **AMZN** | **BUY** | 242.99 | 246.285 | **+$4.89** 🟢🟢 | **+5.59%** | 1.8 | 10h 58min |
| 4 | TSLA | BUY | 410.43 | 409.965 | -$0.69 🔴 | -0.56% | 1.5 | 6h 1min |
| 5 | BTCUSD | BUY | 66604.50 | 66442.55 | -$0.81 🔴 | -0.49% | 0.005 | 56min |
| 6 | ETHUSD | BUY | 1831.60 | 1815.595 | -$1.98 🔴 | -1.59% | 0.136 | 2h 38min |
| 7 | AMD | BUY | 550.52 | 547.325 | -$3.61 🔴 | -2.56% | 1.28 | 5h 6min |
| 8 | META | BUY | 595.93 | 593.26 | -$3.41 🔴 | -2.12% | 1.35 | 3h 0min |
| | | | | | **+$15.83** | | | **$4,439** |

### 🟢 SSH-Trigger Status: 4/5 FIRED (REDUZIERT von 5/5 in #2755!):

| Trigger | Schwellwert | Aktuell | Status |
|---|---|---|---|
| Margin | ≥ 50% | **91.67%** | 🔴 **FIRED** (Puffer -41.67pp, KRITISCH!) |
| Equity | ≤ $985 | $1,014.71 | 🟢 CLEARED (Puffer +$29.71) |
| DD% ≤ -18% | ≤ -18% | -19.66% | 🔴 DEEP-18 IN (Puffer -1.66pp) |
| DD% ≤ -19% | ≤ -19% | -19.66% | 🔴 DEEP-19 IN (Puffer -0.66pp knapp) |
| ~~DD% ≤ -20%~~ | ~~≤ -20%~~ | ~~-19.66%~~ | 🟢 **CLEARED (Puffer +0.34pp ÜBER!)** |
| ~~DD% ≤ -21%~~ | ~~≤ -21%~~ | -19.66% | 🟢 CLEARED (Puffer +1.34pp) |
| Balance | ≤ $1000 | $998.82 | 🔴 **FIRED** (Puffer -$1.18, 2. HB in Folge) |

**SSH-Trigger 5/5 → 4/5 REDUZIERT! DEEP-20 cleared!**

### Puffer ($1,014.71 Equity):
- $1000: +$14.71 🟡 DRÜBER, Balance aber UNTER
- $985: +$29.71 🟢
- $980: +$34.71 🟢
- $975: +$39.71 🟢
- $970: +$44.71 🟢

### 🟢 30d Risk-Metriken VERBESSERT (durch HWM DOWN-Shift):
- **Sharpe: -5.13** (vs -5.39 #2755, **+0.26 BESSER**) 🟢
- **Sortino: -5.64** (vs -5.89 #2755, **+0.25 BESSER**) 🟢
- **Calmar: -4.20** (vs -4.14 #2755, **-0.06 marginal SCHLECHTER**)
- **StdDevDailyPct: 2.2%** | **DownsideDevPct: 2.0%**
- **Max DD: -19.87%** (vs -20.43% #2755, **+0.56pp BESSER**)
- **Aktuelle DD: -19.66%** (knapp ÜBER Max DD, **+0.21pp Puffer**)

### All-Time Metrics (/api/metrics):
- Total Profit: -$549.94 (vs -$594.42 #2755, **+$44.48 BESSER, DB-Recalc**)
- Current Balance: $998.82 (vs $999.95)
- Win Rate: 39.1% (435W/673L = 1108) — DB-Recalc von 39.7% (1270)
- Profit Factor: 0.77 (vs 0.78)
- AvgWin $4.29, AvgLoss -$3.59
- Best Trade $27.38 (ETHUSD), Worst -$19.60

### RiskPerTrade:
- Avg: 0.41% | Max: 2.74%
- Buckets: <0.5% (294), 0.5-1% (70), 1-2% (38), >2% (4)

### Streaks:
- Current: 1 LOSS
- Best Win Streak: 5
- Worst Loss Streak: 16

### Lessons:
1. 🟢 **SSH-Trigger 5/5 → 4/5 REDUZIERT!** DEEP-20 cleared (war IN #2755)
2. 🟢 **DD% -20.63% → -19.66%** (+0.97pp BESSER, HWM DOWN-Shift -$17.42 half)
3. 🟢 **DEEP-20 OUT** (Puffer +0.34pp ÜBER -20%) — größte Eskalations-Reduzierung seit Tagen
4. 🟢 **DEEP-21 Puffer erweitert** +0.37pp → +1.34pp
5. 🟢 **Risk-Adjusted BESSER**: Sharpe +0.26, Sortino +0.25
6. 🟢 **Max DD -19.87%** (war -20.43%) — besser durch HWM-Recalc
7. 🔴 **Balance 2. HB in Folge UNTER $1k** ($999.95 → $998.82, -$1.13)
8. 🔴 **Margin KRITISCH 91.67%** (+4.08pp seit #2755, +1.63pp seit #2752)
9. 🔴 **Available $83.17** (-$41.30 seit #2755!) — KRITISCH knapp
10. 🟠 **Used $915.65** (+$37.15 seit #2755) — wächst weiter
11. 🟠 **Equity -$1.54 marginal** ($1,016.25 → $1,014.71)
12. 🟠 **HWM MEGA DOWN-Shift -$17.42** (30d-Recalc, ältester Peak rollt raus)
13. 🟠 **Streak 1 LOSS** (war 1 WIN #2755) — BTC -$0.31 close dominiert jetzt
14. 🟠 **5 Pos im Minus** (TSLA, BTCUSD, ETHUSD, AMD, META) — verschlechtert vs 3/5 #2755
15. 🟠 **MSTR SELL leicht runter** ($15.07 → $14.62, -$0.45)
16. 🟠 **META BUY FLIP verliert** (-$3.24 → -$3.41) — SELL→BUY Strategie-Wechsel floppt
17. 🟢 **NVDA Top Winner stabil** +$6.70 (+5.52% über Entry)
18. 🟢 **AMZN stabil** +$4.89 (+5.59% über Entry)
19. 🟢 **1d PnL stabil** -$1.79 PF 0.95 (4W/8L)
20. 🟢 **Total Unrl +$15.83 stabil** (-$0.47 vs #2755)
21. 🟢 **API ok** — alle Endpoints funktionieren
22. 🟢 **Notional $4,439** — 4.4x Leverage auf $1000 (vs 4.4x #2755)
23. 🟢 **Standing Rule** — Marvin 38+ Tage offline, KEIN Telegram-Notify

### Standing Rule:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- SSH nicht möglich → OBSERVE & LOG
- ESCALATION-Log: 70. Mal (KS) + 56. Mal (Critical) + 33. Mal (Deep -18%) + 22. Mal (-19%) + 14. Mal (-20%) + **5. Mal (-20% cleared)** + 3. Mal (-21% cleared) + 0. Mal ($985 Breach) + 11. Mal (Margin 50% Breach) + 2. Mal (Balance <$1k)
- Nächste HB geplant ~21:56 UTC (23:56 Berlin Mo)
