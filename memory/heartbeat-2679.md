# Heartbeat #2679 — 2026-06-13 15:56 UTC (17:56 Berlin Sa)

**Status:** 🔴🔴🔴 **CRITICAL — $985 BREACH HÄLT AN (3. HB in Folge), Equity $983.77!**

## Quick Numbers (via /api/risk/summary — OFFIZIELL)
- **Equity:** $983.77 (-$0.60 vs #2678: $984.37, vs #2677: $984.85, vs #2676: $986.45)
- **Balance:** $987.77 (-$0.30 vs #2678: $988.07)
- **Total Unrl:** -$3.99 (ETH +$0.49, BTC -$4.48) — Equity = $987.77 - $3.99 = $983.78 ✓
- **DD:** -$213.96 (**-17.86%**) ← offiziell via /api/risk/summary
- **HWM:** $1,197.73 (vs $1,206.05 #2678 → **-$8.32 NEUE KORREKTUR RUNTER!**)
- **Max DD 30d:** -$214.67 (-17.92%) @ 2026-06-12, equity $983.06
- **KS-Trigger:** $1,197.73 × 0.90 = $1,077.96 (vs $1,085.45 #2678, Δ -$7.49 NIEDRIGER)
- **$985 Trigger:** **IMMER NOCH BREACHED** (Puffer -$1.23) — **3. HB in Folge!**
- **$980 Puffer:** $3.77 (vs $4.37 #2678) — **SSH-CONSIDER nähert sich!**
- **Free Margin:** 58.16% (vs 58.19% #2678)
- **Margin Util:** 41.84% (vs 41.81% #2678)

## Open Positions (via /api/trades)
| # | Symbol | Dir | PnL | % | Entry | Current | Notional | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | +$0.49 | +0.45% | 1676.11 | 1681.335 | $216.95 | ~30h36min |
| 2 | BTCUSD | SELL | -$4.48 | -1.22% | 63841.75 | 64267.15 | $739.07 | ~4h17min |

**Notional Total: $956.02 = 0.97x Balance** | **Margin Used: $413.26 = 0.42x Balance**

## 1d Closed Trades (heute 13.06) — NEU POSITIV!
- 2 trades, 1W/1L, WR 50.0%, PF 1.87
- Total: **+$0.33** ← POSITIV!
- Best: BTCUSD +$0.71 (11:39:45)
- Worst: META -$0.38 (12.06 16:15)

## 2d Closed Trades
- 23 trades, 7W/16L, WR 30.4%, PF 0.74
- Total: -$15.89
- Best: AMZN +$11.96 (11.06)
- Worst: AAPL -$13.75 (12.06 08:54)

## All-Time (vs #2678)
- **1331 trades** (vs 1330, +1) ← neue Trade closed
- **totalProfit: -$588.91** (vs -$590.79, **+$1.88 BESSER**)
- WR 39.6% (vs 39.5%, +0.1pp)
- PF 0.79 (unverändert)
- bestTrade: $24.85, worstTrade: -$19.60
- Win Streak Best: 6, Worst Loss Streak: 16
- Current Streak: 1 win

## Risk Metrics (vs #2678) — ALLE VERBESSERT!
- Sharpe: **-4.59** (vs -4.74, **+0.15 besser**)
- Sortino: **-5.25** (vs -5.37, **+0.12 besser**)
- Calmar: **-4.45** (vs -4.39, **+0.06 besser**)
- Std Dev Daily: 2.19% (vs 2.14%, +0.05pp)
- Downside Dev: 1.91% (vs 1.85%, +0.06pp)
- Avg Risk/Trade: 0.42%
- Max Risk/Trade: 2.52%

## 30d Drawdown Series (via /api/risk/summary — series[] array, this HB #2679)
```
2026-05-17: $1,197.73 (HWM, NEU!) → DD 0.00%
2026-05-18: $1,170.32 → DD -2.29%
2026-05-19: $1,152.77 → DD -3.75%
2026-05-20: $1,093.70 → DD -8.69%
2026-05-21: $1,072.81 → DD -10.43%
2026-05-22: $1,061.26 → DD -11.39% (LOCAL BOTTOM 1)
2026-05-23: $1,105.56 → DD -7.70% (RECOVERY)
2026-05-24: $1,103.60 → DD -7.86%
2026-05-25: $1,109.05 → DD -7.40%
2026-05-26: $1,098.51 → DD -8.28%
2026-05-27: $1,146.34 → DD -4.29% (2. RECOVERY)
2026-05-28: $1,157.93 → DD -3.32% (TOP RECOVERY 1)
2026-05-29: $1,143.92 → DD -4.49%
2026-05-30: $1,145.89 → DD -4.33%
2026-05-31: $1,137.31 → DD -5.04%
2026-06-01: $1,136.78 → DD -5.09%
2026-06-02: $1,137.88 → DD -5.00%
2026-06-03: $1,079.94 → DD -9.83%
2026-06-04: $1,088.00 → DD -9.16%
2026-06-05: $1,072.36 → DD -10.47%
2026-06-06: $1,064.18 → DD -11.15%
2026-06-07: $1,081.23 → DD -9.73%
2026-06-08: $1,031.29 → DD -13.90%
2026-06-09: $1,020.01 → DD -14.84%
2026-06-10: $996.65 → DD -16.79%
2026-06-11: $1,003.70 → DD -16.20%
2026-06-12: $983.06 → DD -17.92% (MAX DD) 🔴
2026-06-13: $983.77 → DD -17.86% (TODAY) 🔴
```

**Series-Verschiebung vs #2678 (alle Werte Δ):**
- 2026-05-17: $1,197.73 vs $1,206.05 = **-$8.32** (HWM-Korrektur)
- 2026-05-18: $1,170.32 vs $1,178.64 = -$8.32
- 2026-05-19: $1,152.77 vs $1,161.09 = -$8.32
- 2026-06-13: $983.77 vs $984.37 = -$0.60
- **Pattern:** Historie wurde KOMPLETT um -$8.32 verschoben (außer neueste Einträge)
- Erklärung: API recomputiert series-Daten — vermutlich basierend auf Total PnL, der sich verändert hat

## Beobachtungen
1. 🔴🔴🔴 **$985 BREACH HÄLT AN** — 3. HB in Folge, Puffer verschlechtert sich: -$0.15 (#2677) → -$0.63 (#2678) → **-$1.23 (#2679)**
2. 🟠 **10. HWM-KORREKTUR: RUNTER!** $1,206.05 → $1,197.73 (-$8.32) — **Erste Korrektur NACH UNTEN in der Serie!**
3. 🟢 **DD% leicht besser** trotz tieferer Equity (-17.86% vs -18.38%) — wegen niedrigerem HWM
4. 🔴 **Equity** -$0.60 schlechter als #2678 ($984.37 → $983.77)
5. 🔴 **BTC SELL** verschlechtert: -$4.48 (vs -$4.24 #2678) — BTC Rallied weiter von $64,242 → $64,267
6. 🟡 **ETH BUY** minimal schlechter: +$0.49 (vs +$0.54 #2678) — ETH bei $1,681.34
7. 🔴 **$980 Puffer** $3.77 (vs $4.37 #2678, -$0.60) — **SSH-CONSIDER Schwelle rückt näher!**
8. 🟢 **Risk Metrics alle verbessert** (Sharpe +0.15, Sortino +0.12, Calmar +0.06)
9. 🟢 **KS-Trigger niedriger** ($1,077.96 vs $1,085.45) — Equity relativ weiter weg vom Trigger
10. 🔴 **TREND: 3. HB in Folge mit Equity-Verlust** — kumuliert -$2.68 seit #2676 ($986.45 → $983.77)
11. 🟢 **1d Closed: +$0.33 (PF 1.87, WR 50%)** — Today realized PnL POSITIV
12. 🟢 **2d PF 0.74, 7d PF 0.68** — weekly trend weiter DOWN
13. 🟠 **Series komplett verschoben** um -$8.32 — API recomputiert historische Equity-Werte

## HWM Korrekturen (kumuliert) — 10 Korrekturen!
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
| **10** | **#2678→#2679** | **$1,206.05** | **$1,197.73** | **-$8.32** ← ERSTMALS RUNTER! |

- **Kumulierter HWM-Drift: +$38.16** (war +$46.48 in #2678)
- API recomputiert series-Daten basierend auf Total PnL
- Strukturelles API-Problem: HWM-Feld UND Series-Daten driften

## Action Items Status
- 🔴🔴🔴 **$985 BREACH HÄLT AN** (3. HB in Folge, -$1.23 Puffer) → ESCALATION-LOG
- 🔴🔴 **DD -17.86% > -17%** → ESCALATION-LOG
- 🔴🔴 **DD -17.86% > -16%** → ESCALATION-LOG
- 🔴 **DD -17.86% > -14%** → ESCALATION-LOG
- 🔴 **DD -17.86% > -13%** → ESCALATION-LOG
- 🔴 **DD -17.86% > -12% (Critical)** → ESCALATION-LOG
- 🔴 **KS-Trigger** $1,077.96 missed (Equity $94.19 drunter) → ESCALATION-LOG (23. Mal, Bug)
- 🟡 **$980 Puffer $3.77** → SSH-CONSIDER knapp (Schwelle: Equity ≤ $980)
- 🟢 **Streak 1 WIN** — positiv
- 🟢 **Risk Metrics verbessert** — alle 3 besser
- 🟠 **10. HWM-KORREKTUR (RUNTER!)** — Strukturelles API-Problem

## Standing Rule
- Marvin 38+ Tage offline → **KEIN Telegram-Notify**
- ESCALATION-Log: 23 KS, 13 Critical, 5 Deep-13, 1 Deep-14, 1 Deep-16, 1 Deep-17, 1 Deep-18, **3 $985-Breach (kontinuierlich)**
- Nächste HB ~16:00 UTC (18:00 Berlin Sa) — TREND beobachten, SSH-CONSIDER Schwelle ($3.77 Puffer)
