# HB #2755 (20:56 UTC / 22:56 Berlin Mo 15.06) — cron-event

## 🟡 STATUS: BALANCE SLIPPED BACK UNDER $1k! $1,002.97 → $999.95 (-$3.02), Equity $1,016.25 (-$5.56), DD% -20.63% (TIEFER, Puffer -0.63pp), 8 OPEN POS +$16.30 UNRL, BTCUSD FLIP NEU!

### Key Data (API-Live 20:56 UTC):
- **Balance: $999.95** (vs $1,002.97 #2754, **-$3.02 SCHLECHTER, wieder UNTER $1k!**)
- **Equity: $1,016.25** (vs $1,021.81 #2754, **-$5.56 SCHLECHTER**)
- **HWM: $1,280.44** (stabil, kein UP-Shift)
- **DD%: -20.63%** (vs -20.20% #2754, **-0.43pp TIEFER**, Puffer -0.63pp zu -21%)
- **🟡 DEEP-20 IN (Puffer -0.63pp)** — TIEFER als #2754 (-0.20pp)
- **🟢 DEEP-21 OUT (Puffer +0.37pp)** — geclearet, aber Puffer geschrumpft (war +0.80pp)
- **🟡 Balance Trigger FIRED!** (war geclearet in #2754, jetzt $999.95)
- **Total Unrl: +$16.30** (vs +$18.22 #2754, -$1.92)
- **8 Open Positions** (stabil)
- **Notional ~$4,378** (stabil)
- **Margin Util: 87.59%** (stabil hoch)
- **Free Margin: 12.41%** ($124.47 verfügbar)
- **Live Win Rate: 37.5% (3W/5L)** (stabil)
- **Streak: 1 WIN** (stabil, vs 1 WIN #2754)

### 🟠 1d PnL UPDATE:
- **12 closed trades** (vs 11 #2754): 4W/8L, **-$1.79 PF 0.95** (vs -$1.48 PF 0.96)
- **NEU: BTCUSD Close 20:30:25 PnL -$0.31** (alter SELL @66502.05)

### 8 OPEN POSITIONS (3 WIN / 5 LOSS):

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | MSTR | SELL | 134.38 | 130.86 | +15.07 🟢🟢🟢 | +10.72% | 5.23 | 4h 5min |
| 2 | NVDA | BUY | 209.43 | 212.12 | +6.58 🟢🟢 | +5.42% | 2.9 | 9h 35min |
| 3 | AMZN | BUY | 242.99 | 246.39 | +5.16 🟢🟢 | +5.90% | 1.8 | 10h 28min |
| 4 | TSLA | BUY | 410.43 | 409.98 | -0.67 🔴 | -0.54% | 1.5 | 5h 31min |
| 5 | 🆕 BTCUSD | BUY | 66604.50 | 66480.65 | -0.64 🔴 | -0.38% | 0.005 | 26min |
| 6 | ETHUSD | BUY | 1831.60 | 1815.30 | -2.02 🔴 | -1.62% | 0.136 | 2h 8min |
| 7 | AMD | BUY | 550.52 | 547.13 | -3.94 🔴 | -2.80% | 1.28 | 4h 36min |
| 8 | META | BUY | 595.93 | 593.34 | -3.24 🔴 | -2.01% | 1.35 | 2h 30min |

### 🆕 BOT-AKTIVITÄT seit #2754 (30min):
- 🆕 **BTCUSD FLIP**: SELL @66502.05 → CLOSED -$0.31 (20:30:25) → NEU BUY @66604.50 size 0.005 (20:30:26, +1 Sekunde!)
- ⚠️ TSLA FLIP: +$0.22 → -$0.67 (Wieder zurück in Verlust)
- ✅ META erholt: -$3.82 → -$3.24 (+$0.58)
- ⚠️ AMD verschlechtert: -$3.72 → -$3.94 (-$0.22)
- ⚠️ ETHUSD verschlechtert: -$1.48 → -$2.02 (-$0.54)
- ✅ AMZN erholt: +$4.52 → +$5.16 (+$0.64)
- ⚠️ MSTR leicht runter: +$16.38 → +$15.07 (-$1.31)
- ✅ NVDA leicht rauf: +$6.26 → +$6.58 (+$0.32)

### SSH-Trigger Status (5/5 FIRED, 0/5 CLEARED!):
- ~~Margin ≥ 50%~~ → 🔴 BREACHED (87.59% Used, 12.41% Free $124.47)
- ~~Equity ≤ $985~~ → 🟢 CLEARED (Puffer +$31.25)
- ~~DD% ≤ -18%~~ → 🔴 DEEP-18 IN (Puffer -2.63pp)
- ~~DD% ≤ -19%~~ → 🔴 DEEP-19 IN (Puffer -1.63pp)
- ~~DD% ≤ -20%~~ → 🟡 DEEP-20 IN (Puffer -0.63pp)
- ~~DD% ≤ -21%~~ → 🟢 CLEARED (Puffer +0.37pp, geschrumpft von +0.80pp)
- **🆕 Balance ≤ $1,000** → 🔴 **FIRED** ($999.95, Puffer -$0.05!)

### Puffer ($1,016.25 Equity):
- $1000: -$16.25 🔴 **DRUNTER**
- $985: +$31.25
- $980: +$36.25
- $975: +$41.25
- $970: +$46.25
- $960: +$56.25

### 30d Risk-Metriken (/api/risk/summary):
- Sharpe: -5.39 (stabil)
- Sortino: -5.89 (stabil)
- Calmar: -4.14 (vs -4.13 #2754, -0.01)
- Max DD: -20.43%, aktuelle DD -20.63% (0.20pp UNTER Max DD = NEUER TIEF-PUNKT seit #2748!)

### All-Time Metrics (/api/metrics, DB-Recalc):
- Total Profit: -$594.42 (vs -$594.11 #2754, -$0.31 SCHLECHTER durch BTCUSD close)
- Current Balance: $999.95 (vs $1,003.04 #2754, -$3.09)
- Win Rate: 39.7% (507W/763L = 1270)
- Profit Factor: 0.78
- AvgWin $4.13, AvgLoss -$3.52
- Best Trade $27.38, Worst -$19.60

### Lessons:
1. 🟠 **Balance SLIPPED unter $1,000!** $1,002.97 → $999.95 — Trigger fired, nur -$0.05 Puffer
2. 🟠 **DD% -20.63%** TIEFER als #2754 (-0.43pp) — neuer Tiefpunkt
3. 🟠 **DEEP-20 Puffer geschrumpft** von -0.20pp → -0.63pp
4. 🟠 **DEEP-21 Puffer geschrumpft** von +0.80pp → +0.37pp — fast auch fired
5. 🟠 **Max DD RECALC**: -20.43% → aktuelle DD -20.63% ist TIEFER, neuer Effektiv-Max
6. 🟠 **5/5 SSH-Trigger jetzt FIRED** (war 4/5) — Balance-Trigger neu hinzu
7. 🆕 **BTCUSD FLIP** aktiv: SELL-Position mit -$0.31 close, sofort neuer BUY @66604.50
8. 🟠 TSLA FLIP: +$0.22 → -$0.67 — Markterholung verpufft
9. 🟠 5 Pos im Minus, 3 im Plus — Verhältnis verschlechtert (war 4/4)
10. 🟠 MSTR SELL +$15.07 — leichter Rückgang von +$16.38, aber immer noch TOP WINNER
11. 🟠 AMD -$3.94 — verschlechtert sich weiter (war -$3.24 in #2752)
12. 🟠 ETHUSD -$2.02 — verschlechtert sich (war -$1.48 #2754)
13. 🟢 1d PnL -$1.79 PF 0.95 — fast Break-Even, stabil
14. 🟢 Total Unrl +$16.30 — noch im Plus
15. 🟢 Margin 87.59% stabil — Free $124.47
16. 🟢 Bot macht FLIP-Operationen (BTCUSD SELL→CLOSE→BUY in 1 Sek)
17. 🟢 OBSERVE-MODE bleibt — SSH nicht möglich, Marvin offline
18. 🟢 API ok — alle Endpoints funktionieren
19. 🟢 Streak 1 WIN stabil
20. 🟢 Standing Rule: Marvin 38+ Tage offline → KEIN Telegram-Notify

### Standing Rule:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- SSH nicht möglich → OBSERVE & LOG
- ESCALATION-Log: 69. Mal (KS) + 55. Mal (Critical) + 32. Mal (Deep -18%) + 21. Mal (-19%) + 13. Mal (-20%) + 3. Mal (-21% cleared) + 0. Mal ($985 Breach) + 10. Mal (Margin 50% Breach) + **1. Mal (Balance <$1k)**
- Nächste HB geplant ~21:26 UTC (23:26 Berlin Mo)
