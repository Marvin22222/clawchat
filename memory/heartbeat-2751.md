# Heartbeat #2751 — 15.06.2026 17:56 UTC / 19:56 Berlin Mo

## 🔴 KRITISCH: Margin 66.76% BREACHED (+23pp in 30min!)

### Eckdaten
- **Equity:** $1,014.82 (-$2.22 vs #2750)
- **Balance:** $998.48 (-$0.24, **-1.52 UNTER $1000 FLOOR!**)
- **HWM:** $1,278.77 (+$3.16 UP-Shift)
- **DD%:** -20.64% (**DEEP-20 IN knapp, Puffer -0.64pp**)
- **Margin Used:** $677.50 / Available $321.14 / FreeMargin 32.10%
- **Margin%:** 66.76% 🔴🔴 (vs 43.67% #2750, **+23.09pp BREACHED**)

### SSH-Trigger 3/5 FIRED
1. 🔴 Margin 66.76% (vs 50% Threshold, Puffer -16.76pp)
2. 🔴 DD% -20.64% (DEEP-20 IN, Puffer -0.64pp)
3. 🔴 Balance $998.48 (unter $1000 Floor, -$1.52)
4. 🟢 Equity $1,014.82 (Puffer +$14.82)
5. 🟢 DEEP-21 OUT (Puffer +0.36pp)

### 6 Open Positions
| Symbol | Direction | Size | Entry | Current | PnL | % | Status |
|--------|-----------|------|-------|---------|-----|---|--------|
| TSLA | BUY | 1.5 | 410.43 | 411.46 | +$1.22 | +0.99% | 🟢 |
| NVDA | BUY | 2.9 | 209.43 | 212.045 | +$6.40 | +5.27% | 🟢🟢 |
| BTCUSD | BUY | 0.0051 | 65606.65 | 66824.25 | +$5.24 | +3.13% | 🟢🟢 |
| AMZN | BUY | 1.8 | 242.99 | 246.255 | +$4.98 | +5.69% | 🟢 |
| **AMD** | **BUY** | **1.28** | **550.52** | **548.87** | **-$1.95** | **-1.21%** | 🔴 **NEU 16:20:34** |
| **MSTR** | **SELL** | **5.23** | **134.38** | **133.865** | **+$1.94** | **+1.38%** | 🟢 **NEU 16:20:37** |

**Total Unrl: +$17.83** (vs +$18.44 #2750, -$0.61)
**Notional: ~$2,144**
**Win Rate Live: 83.3% (5W/1L)** 🟢

### Metriken
- **1d:** 10t 3W/7L **-$4.89** PF 0.85
- **7d:** 90t 28W/62L **-$82.45** PF 0.66 WR 31.1% (vs 91t 29W/63L -$89.90 #2750, **+$7.45 BESSER**)
- **30d:** 407t **-$247.65** PF 0.74 WR 37.1% (vs -$243.69 #2750)
- **All-time:** WR 37.4%, realizedTotalPnl **-$1,586.28** (2,251 trades — historical DB)
- **Streak:** 2 LOSS (TSLA -$8.30 + MSTR -$10.71 closes)
- **Best Win Streak:** 5
- **Worst Loss Streak:** 17 (+1 vs #2750!)

### Risk-Adjusted (aus /api/risk/summary)
- **Sharpe: -5.50** (vs -2.74 #2749, **-2.76 SCHLECHTER**)
- **Sortino: -6.00** (vs -3.37 #2749, **-2.63 SCHLECHTER**)
- **Calmar: -4.15** (vs -3.58 #2749, **-0.57 SCHLECHTER**)
- Drawdown current: -$262.53
- Max DD: -20.64%
- riskPerTrade avg 0.41%, max 2.74%

### Puffer-Status
- **🟢 $985:** +$29.82 Puffer
- **🟡 $1000 Equity:** +$14.82 Puffer (vs +$17.04 #2750, -$2.22)
- **🔴 $1000 Balance:** -$1.52 UNTER FLOOR

### 🚨 LESSONS HB #2751
1. 🔴🔴 **MARGIN-BREACH IN 30min** — 43.67% → 66.76% (+23.09pp!)
2. 🟡 **2 NEUE POS** — AMD BUY 1.28 @550.52 -$1.95 (verlor -$7 Notional), MSTR SELL 5.23 @134.38 +$1.94 (SELL-Flop diesmal umgekehrt, SELL gewinnt!)
3. 🔴 **DEEP-20 IN knapp** -0.64pp Puffer — 1pp Bewegung und DEEP-21 Trigger
4. 🔴 **SSH 3/5** — alle 3 Haupttrigger MARGIN+DD-20+Balance-<$1000 aktiv
5. 🟡 **Risk-Adjusted ALLE schlechter** — Sharpe/Sortino/Calmar -2.7/-2.6/-0.6
6. 🟢 **7d-Metriken BESSER** +$7.45 vs #2750
7. 🟢 **Live WR 83.3%** — 5/6 Open-Pos profitabel
8. 🟡 **Worst Loss Streak 17** (+1 vs #2750 — läuft!)
9. 🟡 **Available $321.14 = 32% des Equity** — kritisch wenig freie Margin

### ESCALATION-Log Updates
- 66. Mal (KS) + 52. Mal (Critical) + 29. Mal (Deep -18%) + 18. Mal (-19%) + 10. Mal (-20% NEU) + 2. Mal (-21% cleared) + 0. Mal ($985 Breach) + 8. Mal (Margin 50% Breach, jetzt 66.76%!)

### Action Items
- ❌ Nächste HB planmäßig um ~18:26 UTC (20:26 Berlin Mo)
- 🔴 Bei DD% < -21% Trigger → DEEP-21 ESCALATION
- 🔴 Bei Margin > 70% → Critical Margin Alert
- 🟡 Bei Equity < $1000 → Balance-Floor Breach
- 📝 Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule)

### Notizen
- AMD & MSTR wurden beide 16:20:34/37 eröffnet — gleiche Minute! Vermutlich Signal-getriggert.
- MSTR SELL 5.23 ist GRÖSSER als vorherige 3.54 (+48% Size) — Bot skaliert aggressiv
- DD% knapp über DEEP-20 → bei kleinem Equity-Drop DEEP-21
- Risk-Adjusted Metrics aus 30d-Window (HWM $1,278.77, Window 2026-05-17 bis heute)
