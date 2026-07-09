# Heartbeat #2682 — 2026-06-13 17:26 UTC (19:26 Berlin Sa)

**Status:** 🟢🟢 **RECOVERY BESTÄTIGT — $985 BREACH BEENDET, DD -16.80%!**

## Quick Numbers (via /api/risk/summary — OFFIZIELL)
- **Equity:** $989.21 (vs $983.77 #2679, **+$5.44 BESSER** 🟢 in 90min)
- **Balance:** $989.60 (vs $987.77 #2679, +$1.83 BESSER 🟢)
- **Total Unrl:** -$0.39 (ETH -$0.23, BTC -$0.16) — Equity = $989.60 - $0.39 = $989.21 ✓
- **DD:** -$199.72 (**-16.80%**) ← offiziell via /api/risk/summary (vs -17.86% #2679, **+1.06pp BESSER** 🟢)
- **HWM:** $1,188.93 (vs $1,197.73 #2679 → **-$8.80 KORREKTUR RUNTER #11!**)
- **Max DD 30d:** -$199.72 (-16.80%) @ 2026-06-13, equity $989.21 (NEU)
- **KS-Trigger:** $1,188.93 × 0.90 = $1,070.04 (vs $1,077.96 #2679, Δ -$7.92 NIEDRIGER)
- **$985 Trigger:** **NICHT MEHR BREACHED!** Puffer **+$4.21** (vs -$1.23 #2679) — **TRENDWENDE!**
- **$980 Puffer:** $9.21 (vs $3.77 #2679, **+$5.44** 🟢) — SSH-CONSIDER weit weg!
- **Free Margin:** **81.07%** (vs 58.16% #2679, **+22.91pp** 🟢🟢)
- **Margin Util:** **18.93%** (vs 41.84% #2679, **HALBIERT!** 🟢🟢)

## Open Positions (via /api/trades) — KOMPLETT ANDERS!
| # | Symbol | Dir | PnL | % | Entry | Current | Size | Notional | Alter |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BTCUSD | **BUY** | -$0.16 | -0.15% | 64021.1 | 63990.9 | 0.0034 | $217.57 | **~7min** (NEU!) |
| 2 | ETHUSD | BUY | -$0.23 | -0.21% | 1676.11 | 1674.915 | 0.129 | $215.91 | ~32h |

**Notional Total: $433.48** (vs $956.02 #2679, **-54.6% HALBIERT!** 🟢)
**Margin Used: $187.34** (vs $413.26 #2679) — **0.19x Balance** (vs 0.42x)

**WICHTIG:** Der BTC SELL ($63,841.75) wurde 17:19:26 GECLOSE (-$1.78, vermutlich SL) und SOFORT ein neuer BTC BUY @ $64,021.10 (17:19:27) eröffnet — **DIRECTION-FLIP**! Size aber VIEL kleiner: 0.0034 vs 0.0115.

## 1d Closed Trades (heute 13.06) — UPDATED
- 2 trades, 1W/1L, WR 50.0%, **PF 0.40** (vs 1.87 #2679)
- Total: **-$1.07** (vs +$0.33 #2679, -$1.40 schlechter)
- Best: BTCUSD +$0.71 (11:39:45)
- **Worst: BTCUSD -$1.78 (17:19:26)** ← alter BTC SELL geclosed mit Verlust

## 2d Closed Trades — UPDATED
- 24 trades, 7W/17L, WR 29.2%, PF 0.72
- Total: -$17.67 (vs -$15.89 #2679, -$1.78 schlechter)
- Best: AMZN +$11.96, Worst: AAPL -$13.75

## 7d Closed Trades — UPDATED
- 103 trades, 38W/65L, WR 36.9%, **PF 0.70** (vs 0.69 #2679)
- Total: -$75.12 (vs -$80.46 #2679, **+$5.34 BESSER** 🟢)
- Best: TSLA +$20.55, Worst: AAPL -$13.75

## All-Time (vs #2679)
- **1336 trades** (vs 1331, **+5**) — neue Trades closed
- **totalProfit: -$585.36** (vs -$588.91, **+$3.55 BESSER** 🟢)
- WR **39.4%** (vs 39.6%, -0.2pp)
- PF **0.79** (unverändert)
- bestTrade: $24.85, worstTrade: -$19.60
- Win Streak Best: 6, Worst Loss Streak: 16
- **Current Streak: 1 LOSS** (vs 1 WIN #2679)

## Risk Metrics (vs #2679) — MEIST VERBESSERT
- **Sharpe: -4.29** (vs -4.59, **+0.30 besser** 🟢)
- **Sortino: -5.02** (vs -5.25, **+0.23 besser** 🟢)
- Calmar: -4.60 (vs -4.45, -0.15 schlechter)
- Std Dev Daily: 2.17% (vs 2.19%, -0.02pp 🟢)
- Downside Dev: 1.85% (vs 1.91%, -0.06pp 🟢)
- Avg Risk/Trade: 0.42% (unverändert)
- Max Risk/Trade: 2.51% (vs 2.52%)

## 30d Drawdown Series (via /api/risk/summary — series[] array, this HB #2682)
```
2026-05-17: $1,188.93 (HWM, -$8.80 DOWN vs #2679) → DD 0.00%
2026-05-18: $1,161.52 (-$8.80 shift) → DD -2.31%
2026-05-19: $1,143.97 → DD -3.78%
2026-05-20: $1,084.90 → DD -8.75%
2026-05-21: $1,064.01 → DD -10.51%
2026-05-22: $1,052.46 → DD -11.48% (LOCAL BOTTOM 1)
2026-05-23: $1,096.76 → DD -7.75% (RECOVERY)
2026-05-24: $1,094.80 → DD -7.92%
2026-05-25: $1,100.25 → DD -7.46%
2026-05-26: $1,089.71 → DD -8.35%
2026-05-27: $1,137.54 → DD -4.32% (2. RECOVERY)
2026-05-28: $1,149.13 → DD -3.35% (TOP RECOVERY 1)
2026-05-29: $1,135.12 → DD -4.53%
2026-05-30: $1,137.09 → DD -4.36%
2026-05-31: $1,128.51 → DD -5.08%
2026-06-01: $1,127.98 → DD -5.13%
2026-06-02: $1,129.08 → DD -5.03%
2026-06-03: $1,072.31 → DD -9.81%
2026-06-04: $1,088.10 → DD -8.48%
2026-06-05: $1,072.46 → DD -9.80%
2026-06-06: $1,064.28 → DD -10.48%
2026-06-07: $1,081.33 → DD -9.05%
2026-06-08: $1,038.51 → DD -12.65%
2026-06-09: $1,027.23 → DD -13.60%
2026-06-10: $1,003.87 → DD -15.57%
2026-06-11: $1,010.92 → DD -14.97%
2026-06-12: $990.28 (vs $983.06 #2679) → DD -16.71% (vs -17.92%, -$0.10 schlechter)
2026-06-13: $989.21 (vs $983.77 #2679) → DD -16.80% (TODAY) (vs -17.86% #2679, +$5.44 besser)
```

**Series-Verschiebung vs #2679:**
- 2026-05-17: $1,188.93 vs $1,197.73 = **-$8.80** (HWM-Korrektur DOWN)
- 2026-05-18: $1,161.52 vs $1,170.32 = -$8.80
- 2026-05-19: $1,143.97 vs $1,152.77 = -$8.80
- 2026-06-12: $990.28 vs $983.06 = +$7.22 (API recompute, alter Tag)
- 2026-06-13: $989.21 vs $983.77 = +$5.44 (Equity-Δ today)
- **Pattern:** Historie komplett um -$8.80 verschoben + Equity stieg um +$5.44

## Beobachtungen
1. 🟢🟢 **$985 BREACH BEENDET!** Puffer von -$1.23 → **+$4.21** — TRENDWENDE BESTÄTIGT (3. HB in Folge war BREACH, jetzt WIEDER drüber)
2. 🟢🟢 **DD -17.86% → -16.80%** (+1.06pp BESSER) — erste signifikante DD-Verbesserung seit 12.06!
3. 🟢🟢 **Equity $989.21** vs $983.77 = +$5.44 in 90min 🟢
4. 🟢🟢 **Margin 41.84% → 18.93%** — HALBIERT! (BTC SELL close + neuer BTC BUY mini-Size)
5. 🟢🟢 **Notional $956.02 → $433.48** — Risiko-Engagement um 55% REDUZIERT
6. 🟢 **$980 Puffer $9.21** (vs $3.77) — SSH-CONSIDER Schwelle entschärft
7. 🟢 **HWM-Korrektur #11 RUNTER** ($1,197.73 → $1,188.93, -$8.80) — Strukturelles API-Problem
8. 🟢 **Risk Metrics verbessert** (Sharpe +0.30, Sortino +0.23)
9. 🟡 **Streak: 1 LOSS** (von 1 WIN) — Bot hat BTC SELL mit -$1.78 geclosed (SL)
10. 🟠 **DIRECTION-FLIP BTC**: SELL → BUY, Size 0.0115 → 0.0034 (VIEL kleiner!) — Bot vorsichtiger
11. 🟡 **KS-Trigger** $1,070.04 (vs $1,077.96) — Equity $80.83 drunter (Bug feuert nicht)
12. 🟢 **AT-PnL -$585.36** (vs -$588.91, +$3.55 BESSER)
13. 🟡 **1d PF 0.40** (vs 1.87) — durch den -$1.78 BTC close
14. 🟡 **2d PF 0.72** (vs 0.74) — minimal schlechter
15. 🟢 **7d PF 0.70** (vs 0.69) — leicht besser
16. 🟠 **TREND:** 1. HB mit Equity-Recovery nach 3 negativen HBs in Folge (#2676/#2677/#2678)

## HWM Korrekturen (kumuliert) — 11 Korrekturen!
| # | HB | Old HWM | New HWM | Δ |
|---|---|---|---|---|
| 1 | #2669→#2670 | $1,159.57 | $1,140.56 | -$19.01 |
| 2 | #2670→#2671 | $1,140.56 | $1,140.06 | -$0.50 |
| 3 | #2671→#2672 | $1,140.06 | $1,127.59 | -$12.47 |
| 4 | #2672→#2673 | $1,127.59 | $1,142.20 | +$14.61 |
| 5 | #2673→#2674 | $1,142.20 | $1,149.14 | +$6.94 |
| 6 | #2674→#2675 | $1,149.14 | $1,181.15 | +$32.01 |
| 7 | #2675→#2676 | $1,181.15 | $1,190.34 | +$9.19 |
| 8 | #2676→#2677 | $1,190.34 | $1,194.81 | +$4.47 |
| 9 | #2677→#2678 | $1,194.81 | $1,206.05 | +$11.24 |
| 10 | #2678→#2679 | $1,206.05 | $1,197.73 | -$8.32 |
| **11** | **#2679→#2682** | **$1,197.73** | **$1,188.93** | **-$8.80** ← RUNTER! |

- **Kumulierter HWM-Drift: +$29.36** (war +$38.16 in #2679) — durch 2 DOWN-Korrekturen
- API recomputiert series-Daten basierend auf Total PnL

## Action Items Status
- 🟢🟢🟢 **$985 BREACH BEENDET!** Equity $989.21 > $985 = Puffer +$4.21 — TRENDWENDE
- 🔴🔴 **DD -16.80% > -16%** → ESCALATION-LOG
- 🔴🔴 **DD -16.80% > -15%** → ESCALATION-LOG
- 🔴🔴 **DD -16.80% > -14%** → ESCALATION-LOG
- 🔴🔴 **DD -16.80% > -13%** → ESCALATION-LOG
- 🔴🔴 **DD -16.80% > -12% (Critical)** → ESCALATION-LOG
- 🔴🔴 **DD -16.80% > -10%** → ESCALATION-LOG
- 🔴 **KS-Trigger** $1,070.04 missed (Equity $80.83 drunter) → ESCALATION-LOG (24. Mal, Bug)
- 🟢 **$980 Puffer $9.21** — SSH-CONSIDER weit weg
- 🟢 **Streak 1 LOSS** (von 1 WIN)
- 🟢 **Risk Metrics verbessert** (Sharpe +0.30, Sortino +0.23)
- 🟠 **11. HWM-KORREKTUR (RUNTER)** — Strukturelles API-Problem
- 🟠 **Bot Direction-Flip BTC** SELL → BUY mit VIEL kleinerer Size — vorsichtiger

## Standing Rule
- Marvin 38+ Tage offline → **KEIN Telegram-Notify**
- ESCALATION-Log: 24 KS, 14 Critical, 7 Deep-13, 8 Deep-14, 3 Deep-16, 6 Deep-17, 1 Deep-18, 3 $985-Breach (BEENDET)
- Nächste HB ~18:00 UTC (20:00 Berlin Sa) — TREND bestätigen, RECOVERY weiter?
