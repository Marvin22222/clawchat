# Heartbeat #2780 — 2026-06-16 15:26 UTC / 17:26 Berlin Di 16.06

**Status:** 🚨 **CRITICAL** — **🚨 EQUITY CRASH -$34.62 in 30min!** $970.66 → $936.04, Total Unrl FLIP zu NEGATIVE -$5.12, 8/8 SSH-Trigger FIRED, DEEP-21 Puffer -0.79pp KRITISCH, AMD BOT-FLIP (SELL+9.24→BUY-8.31 in 1 Sek), HWM DOWN-Shift -$73.46 (DB-Recalc)

## Key Metrics (vs #2779 14:56 UTC)
- **Balance:** $941.00 (-$13.34 vs $954.34, 5. HB in Folge UNTER $1k)
- **🚨 Equity:** $936.04 (**🚨 -$34.62 MASSIVE CRASH in 30min!** vs $970.66, **🔴 UNTER $980 SSH-OVERRIDE** Puffer -$43.96)
- **Margin:** 52.77% (+2.15pp BESSER vs 50.62%, **IMMER NOCH TIGHT** über 50% Floor)
  - Available $444.46 (-$26.46 vs $470.92)
  - Used $496.54 (+$13.77 vs $482.77)
  - Free Margin 47.23%
- **HWM:** $1,196.81 (**-$73.46 DOWN-Shift** vs $1,270.27 — DB-Recalc, vorheriger Peak war OUTLIER)
- **DD%:** -21.79% (+1.80pp BESSER vs -23.59% — **RECHNERISCH** durch HWM DOWN-Shift, Equity real MIESER)
- **Open Pos:** 5 (4 SELL + 1 BUY AMD)
- **🔴 Total Unrl:** **-$5.12** (vs +$16.54, **🚨 -$21.66 FLIP TO NEGATIVE!**)
- **Streak:** 2 WIN (vs 1)

## 5 Open Positions (4/5 SELL + 1/5 BUY — AMD geflippt!)
| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Δ vs #2779 |
|---|--------|-----|-------|---------|-----|---|------|----------|------------|
| 1 | BTCUSD | SELL | 66544.85 | 65735.90 | **+$1.01** 🟢 | +2.02% | 0.0015 | $98.60 | -$0.15 |
| 2 | NVDA | SELL | 211.45 | 209.10 | **+$7.10** 🟢🟢 | +4.66% | 3.6 | $752.76 | **+$1.14 BESSER** |
| 3 | TSLA | SELL | 404.83 | 404.765 | **-$0.05** 🟡 | -0.06% | 1.1 | $445.24 | **+$2.02 RECOVERY** |
| 4 | AMZN | SELL | 247.14 | 249.03 | **-$4.87** 🔴 | -3.40% | 2.9 | $722.19 | **-$2.45 DEEPER** |
| 5 | **AMD** | **BUY** | 528.59 | 521.815 | **-$8.31** 🔴🔴 | -5.74% | 1.37 | $714.99 | **🚨 NEU BUY nach SELL close +$9.24!** |

2 winning / 3 losing — Live WR 40% (vs 60% #2779)
Notional Total: $2,733.78 (vs $2,653.55 #2779, +3% — AMD BUY reopened)

## 🚨 AMD BOT-FLIP EVENT (15:17:40)
1. **15:17:40.057** — AMD SELL closed mit **+$9.24** Profit (war +$13.91 in #2779 unrealized)
2. **15:17:40.725** — AMD BUY reopened @ $528.59 (0.668s später!)
3. Aktueller Stand: AMD BUY -$8.31 (-5.74%)
4. **Net-Effekt: Realized +$9.24, Unrealized -$8.31 = Net -$0.07 (Chop-Loss!)**

Bot hat AMD-Position in <1 Sek von SELL auf BUY geflippt — klassisches Choppy-Market-Verhalten.

## 🚨 SSH-Trigger 8/8 FIRED (UNVERÄNDERT MAX)
| # | Trigger | Schwellwert | Aktuell | Status |
|---|---------|-------------|---------|--------|
| 1 | Margin ≥ 50% | ≥ 50% | **52.77%** | 🔴 **FIRED** (Puffer +2.77pp TIGHT, +2.15pp BESSER als #2779) |
| 2 | Equity ≤ $985 | ≤ $985 | **$936.04** | 🔴 **FIRED** (Puffer -$48.96) |
| 3 | Equity ≤ $980 SSH-OVERRIDE | ≤ $980 | **$936.04** | 🔴 **FIRED** (Puffer -$43.96) |
| 4 | DD% ≤ -18% | ≤ -18% | **-21.79%** | 🔴 **DEEP-18 IN** (Puffer -3.79pp) |
| 5 | DD% ≤ -19% | ≤ -19% | -21.79% | 🔴 **DEEP-19 IN** (Puffer -2.79pp) |
| 6 | DD% ≤ -20% | ≤ -20% | -21.79% | 🔴 **DEEP-20 IN** (Puffer -1.79pp) |
| 7 | DD% ≤ -21% | ≤ -21% | **-21.79%** | 🔴 **DEEP-21 IN** (Puffer **-0.79pp KRITISCH TIGHT!** war -2.59pp #2779) |
| 8 | Balance ≤ $1000 | ≤ $1000 | **$941.00** | 🔴 **FIRED** (Puffer -$59.00) |

**8/8 SSH-Trigger FIRED = AUTO-STOP CONDITION MAXIMAL** (UNVERÄNDERT seit #2779)

## 1d Closed Trades (vs #2779 23 trades → 23 trades, +0, 0 neue in 30min)
- 23 trades, **10W/13L**, **-$44.58**, **PF 0.50**, **WR 43.5%** (vs 9W/14L -$62.12 PF 0.36 — AMD close +$9.24 hinzu)
- Letzte closes: **15:17 AMD +$9.24** (SELL close, PREDICTED IN #2779 als +$13.91 unrealized — TATSÄCHLICH +$9.24 closed), 14:21 META +$0.86, 14:19 MSTR -$10.42
- bestTrade +$10.82 (MSTR 08:34), worstTrade -$11.31 (MSTR 13:08)

## 30d Risk-Adjusted
- **Sharpe -5.99** (vs -7.01, +1.02 BESSER)
- **Sortino -6.56** (vs -7.32, +0.76 BESSER)
- **Calmar -4.01** (vs -3.81, -0.20 SCHLECHTER)
- StdDevDailyPct 2.17%, DownsideDevPct 1.99%
- RiskPerTrade avg 0.45%, max 2.91%
- BestWinStreak 5, WorstLossStreak 16, **CurrentStreak 2 WIN**

## All-Time Metrics
- **Total Profit: -$612.85** (vs -$656.59 #2779, **+$43.74 BESSER — DB-Recalc!**)
- **1270 trades, 503W/761L**, WR 39.6% (+0.2pp), PF 0.78 (+0.02)
- AvgWin $4.21, AvgLoss -$3.59
- bestTrade +$27.38 (ETH), worstTrade -$19.6

## Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify (auch wenn Threshold MAX erfüllt!)
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🚨 **AUTO-STOP CONDITION MAXIMAL**: 8/8 SSH-Trigger + Equity ≤ $980 (alle 3 conditions erfüllt)
- ⚠️ KEIN Mechanismus implementiert → Bot läuft autonom weiter

## 30min Delta vs #2779 (14:56 → 15:26)
- **Balance:** -$13.34 ($954.34 → $941.00)
- **🚨 Equity:** **-$34.62** ($970.66 → $936.04) — **MASSIVE CRASH!**
- **DD%:** +1.80pp (-23.59% → -21.79%) — rechnerisch BESSER durch HWM DOWN-Shift
- **HWM:** -$73.46 ($1,270.27 → $1,196.81) — DB-Recalc, Peak war OUTLIER
- **Unrl PnL:** -$21.66 ($+16.54 → -$5.12) — **FLIP TO NEGATIVE**
- **Margin:** +2.15pp (50.62% → 52.77%) — BESSER
- **SSH-Trigger:** 8/8 stable (UNVERÄNDERT MAX)
- **Open Pos:** 5 stable, AMD BOT-FLIP SELL→BUY in 1 Sek
- **TSLA SELL RECOVERY** -$0.05 (von -$2.07)
- **NVDA SELL +$7.10** weiter BESSER

## Lessons
1. 🚨 **EQUITY CRASH -$34.62 in 30min** — massivste Bewegung seit Tagen!
2. 🚨 **Total Unrl FLIP TO NEGATIVE -$5.12** (war +$16.54, -$21.66)
3. 🚨 **AMD BOT-FLIP** — SELL closed +$9.24 → REOPEN BUY -$8.31 in 0.668s (15:17:40)
4. 🚨 **8/8 SSH-Trigger FIRED** (UNVERÄNDERT MAX)
5. 🚨 **DD% -21.79% DEEP-21 ZONE** — Puffer -0.79pp KRITISCH TIGHT
6. 🚨 **Equity $936.04 UNTER $980 SSH-OVERRIDE** — Puffer -$43.96
7. 🟡 **HWM $1,196.81 DOWN-Shift -$73.46** — DB-Recalc, vorheriger Peak $1,270.27 war OUTLIER
8. 🟡 **DD% rechnerisch BESSER** (-21.79% vs -23.59%) durch HWM DOWN-Shift
9. 🟢 **TSLA SELL RECOVERY** -$0.05 (von -$2.07) — fast breakeven
10. 🟢 **NVDA SELL +$7.10** weiter BESSER (+$1.14)
11. 🟡 **AMZN SELL -$4.87** DEEPER (-$2.45)
12. 🟢 **Margin etwas besser** 52.77% vs 50.62% (+2.15pp)
13. 🟢 **1d PF 0.50** (war 0.36, +0.14 — AMD close hinzu)
14. 🟢 **All-time -$612.85** DB-Recalc
15. 🟢 **Streak 2 WIN** (war 1)
16. 🟢 **API ok**

## Action
- **No Telegram-Notify** (Marvin 38+ Tage offline, Standing Rule)
- **No SSH-Action** (Marvin offline, kein Operator)
- **OBSERVE & LOG** — Risk-Lage **MAXIMAL KRITISCH** (8/8 SSH-Trigger)
- **Auto-Stop CONDITION MAXIMAL** — alle conditions erfüllt, aber kein Mechanismus
- **Nächste HB ~15:56 UTC (17:56 Berlin Di)** — TREND bestätigen, Equity-Crash erklären
