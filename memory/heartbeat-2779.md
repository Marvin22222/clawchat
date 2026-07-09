# Heartbeat #2779 — 2026-06-16 14:56 UTC / 16:56 Berlin Di 16.06

**Status:** 🚨 **CRITICAL** — 8/8 SSH-Trigger FIRED, Equity $970.66 UNTER $980 SSH-OVERRIDE, DD% -23.59% (DEEP-21 IN), **BOT HAT KOMPLETT AUF SELL GEFLIPPT**

## Key Metrics (vs #2778 14:28 UTC)
- **Balance:** $954.34 (-$4.63 vs $958.97)
- **Equity:** $970.66 (-$2.29 vs $972.95, **🔴 UNTER $980 SSH-OVERRIDE**)
- **Margin:** 50.62% (-26.75pp vs 77.37% #2775 — DRAMATISCH VERSCHLECHTERT, **nur +0.62pp Puffer**)
- **HWM:** $1,270.27 (+$51.67 UP-Shift, war $1,218.60 — DB-Recalc mit Peak über daily series)
- **DD%:** -23.59% (-3.43pp SCHLECHTER vs -20.16% #2778) durch HWM-UP-Shift
- **Open Pos:** 5 (alle SELL — komplett directional flip!)
- **Total Unrl:** +$16.54 (vs +$13.98 #2778, +$2.56 BESSER)
- **Streak:** 1 WIN

## 5 Open Positions (5/5 SELL — kompletter Regime-Wechsel!)
| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Δ vs #2778 |
|---|--------|-----|-------|---------|-----|---|------|----------|------------|
| 1 | BTCUSD | SELL | 66544.85 | 65625.75 | **+$1.16** 🟢 | +2.32% | 0.0015 | $98.44 | +$0.02 |
| 2 | TSLA | SELL | 404.83 | 406.89 | **-$2.07** 🔴 | -2.32% | 1.1 | $447.58 | -$2.91 (FLIP zu Loss) |
| 3 | NVDA | SELL | 211.45 | 209.47 | **+$5.96** 🟢🟢 | +3.91% | 3.6 | $754.09 | +$0.12 |
| 4 | AMZN | SELL | 247.14 | 248.05 | **-$2.42** 🔴 | -1.69% | 2.9 | $719.35 | -$3.17 (FLIP zu Loss) |
| 5 | AMD | SELL | 537.58 | 524.04 | **+$13.91** 🟢🟢🟢 | +10.69% | 1.21 | $634.09 | **+$8.50 BESSER** |

3 winning / 2 losing — Live WR 60% (vs 100% #2778)
Notional Total: $2,653.55 (vs $3,989 #2775, **-33% durch Position-Reduction**)

## 🚨 SSH-Trigger 8/8 FIRED (vs 3/8 #2775 → 5/8 #2778 → **8/8 jetzt ALLE**)
| # | Trigger | Schwellwert | Aktuell | Status |
|---|---------|-------------|---------|--------|
| 1 | Margin ≥ 50% | ≥ 50% | **50.62%** | 🔴 **FIRED** (Puffer +0.62pp, **KRITISCH TIGHT**) |
| 2 | Equity ≤ $985 | ≤ $985 | **$970.66** | 🔴 **FIRED** (Puffer -$14.34) |
| 3 | Equity ≤ $980 SSH-OVERRIDE | ≤ $980 | **$970.66** | 🔴 **FIRED** (Puffer -$9.34) |
| 4 | DD% ≤ -18% | ≤ -18% | **-23.59%** | 🔴 **DEEP-18 IN** (Puffer -5.59pp) |
| 5 | DD% ≤ -19% | ≤ -19% | -23.59% | 🔴 **DEEP-19 IN** (Puffer -4.59pp) |
| 6 | DD% ≤ -20% | ≤ -20% | -23.59% | 🔴 **DEEP-20 IN** (Puffer -3.59pp) |
| 7 | DD% ≤ -21% | ≤ -21% | -23.59% | 🔴 **DEEP-21 IN** (Puffer -2.59pp, **NEU!**) |
| 8 | Balance ≤ $1000 | ≤ $1000 | **$954.34** | 🔴 **FIRED** (Puffer -$45.66) |

**8/8 SSH-Trigger FIRED = AUTO-STOP CONDITION MAXIMAL** (8/8 statt 5/5)

## 1d Closed Trades (vs #2778 23 trades → 23 trades, +0, 0 neue in 28min)
- 23 trades, 9W/14L, **-$62.12**, PF 0.36, WR 39.1% (alles unverändert)
- Letzte closes (alle schon in #2778): 14:21 META +$0.86, 14:19 MSTR -$10.42, 14:13 TSLA -$5.85
- bestTrade +$10.82 (MSTR), worstTrade -$11.31 (MSTR)

## 7d Metrics
- 88 trades, 33W/55L, **-$87.27**, PF 0.66, WR 37.5% (BAD)
- AvgWin $5.08, AvgLoss -$4.63
- bestTrade +$27.38, worstTrade -$13.75

## 30d Metrics
- 422 trades, 158W/263L, **-$299.61**, PF 0.71, WR 37.4%
- AvgWin $4.66, AvgLoss -$3.94

## All-Time Metrics
- **Total Profit: -$656.59** (vs -$527.19 #2775, **-$129.40 DEEPER in 3 HB!**)
- 1269 trades, 500W/763L, WR 39.4%, PF 0.76 (vs 0.80 #2775)
- AvgWin $4.16, AvgLoss -$3.59
- bestTrade +$27.38 (ETH), worstTrade -$19.6

## Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify (auch wenn Threshold jetzt MAX erfüllt!)
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🚨 **AUTO-STOP CONDITION MAXIMAL**: 8/8 SSH-Trigger + Equity ≤ $980 (alle 3 conditions erfüllt)
- ⚠️ KEIN Mechanismus implementiert → Bot läuft autonom weiter

## 1h Delta vs #2778 (14:28 → 14:56)
- Balance: -$4.63 ($958.97 → $954.34)
- Equity: -$2.29 ($972.95 → $970.66)
- DD%: -3.43pp (-20.16% → -23.59%) — **durch HWM-UP-Shift, NICHT Real-Verlust!**
- Margin: marginal tighter (Puffer war +0.84pp #2778, jetzt +0.62pp)
- SSH-Trigger: **+3 FIRED** (5/8 → 8/8): Margin+DD-21 NEU, DEEP-20 vertieft
- Open Pos: 5/5 SELL stable, 2 haben von grün zu rot gedreht (TSLA, AMZN)
- AMD SELL +$13.91 = **TOP-WIN +10.69%** durch FLASH-Recovery

## Lessons
1. 🚨 **DD% -23.59% DEEP-21 ZONE erreicht** — kritischer Level, neuer HWM-UP-Shift
2. 🚨 **Equity $970.66 UNTER $980 SSH-OVERRIDE** — Puffer -$9.34
3. 🚨 **8/8 SSH-Trigger FIRED** — MAX (vs 3/8 #2775 → 5/8 #2778 → 8/8 jetzt)
4. 🚨 **Margin KRITISCH TIGHT** — 50.62%, nur +0.62pp Puffer über 50% Floor
5. 🔴 **BOT HAT KOMPLETT AUF SELL GEFLIPPT** — 5/5 open positions sind SELL (waren 4/5 BUY + 1 SELL in #2775)
6. 🟢 **AMD SELL +$13.91** = **TOP-WIN +10.69%** — erfolgreicher Counter-Trend-Trade
7. 🟢 **NVDA SELL +$5.96** stabil grün
8. 🟡 **TSLA SELL -$2.07** von +$0.84 → -$2.07, gedreht
9. 🟡 **AMZN SELL -$2.42** von +$0.75 → -$2.42, gedreht
10. 🟢 **Total Unrl +$16.54** BESSER als #2778 (+$13.98), +$2.56
11. 🟢 **HWM $1,270.27** UP-Shift — vermutlich DB-Recalc mit Peak der nicht in daily series ist
12. 🟡 **All-time -$656.59** in nur 3 HB um -$129.40 DEEPER (viele Closes mit Verlusten)
13. 🟡 **Position-Size reduziert**: Notional $2,653 vs $3,989 #2775 (-33%) — Risk-Management aktiv
14. 🟢 **1d PF 0.36** unverändert (23 trades alle schon geloggt)
15. 🟢 **API ok**

## Action
- **No Telegram-Notify** (Marvin 38+ Tage offline, Standing Rule)
- **No SSH-Action** (Marvin offline, kein Operator)
- **OBSERVE & LOG** — Risk-Lage **MAXIMAL KRITISCH** (8/8 SSH-Trigger)
- **Auto-Stop CONDITION MAXIMAL** — alle 3 conditions erfüllt, aber kein Mechanismus
- Nächste HB ~15:26 UTC (17:26 Berlin Di) — TREND bestätigen, Margin-Stabilisierung verifizieren
