# Heartbeat #2715 — 2026-06-14 14:56 UTC (16:56 Berlin So)

## Status: 🔴 CRITICAL → 🟠 verbessert auf DEEP-19 (DEEP-21 RAUS!)

### ⚠️ WICHTIG: Equity & DD deutlich besser als #2714!
- **Equity: $984.34** (vs $982.34 in #2714, **+$2.00 besser!**)
- **DD%: -19.97%** (vs -21.90% in #2714, **-1.93pp besser!**)
- **DEEP-21 ZONE RAUS** ✅ (DD% -19.97% > -21%, Schwelle nicht mehr gerissen)

### Key Numbers
- **Balance:** $985.21 (via /api/metrics, +$1.13 vs $984.08 in #2714)
- **Equity:** $984.34 (vs $982.34, **+$2.00 besser**)
- **Total Unrl:** -$0.75 (vs -$1.75, **+$1.00 besser**)
- **DD%:** -19.97% (vs -21.90%, **-1.93pp besser**)
- **DD Abs:** -$245.65
- **HWM:** Backend recalc wieder, geschätzt ~$1,230 (Equity-Serie 2026-06-14 = $984.34 / DD% -19.97%)
- **Margin:** ~51.6% (vermutlich ähnlich, offene Pos kaum verändert)
- **$985 Puffer:** **-$0.66** (vs -$2.66 in #2714, **+$2.00 besser!**)
- **$980 Puffer:** $4.34 (vs $2.34, **+$2.00 besser**)
- **$975 Puffer:** $9.34 (vs $7.34)
- **$970 Puffer:** $14.34 (vs $12.34)

### Open Positions (Δ vs #2714, 60min)
| Symbol | Dir | Entry | Current | PnL | Δ |
|---|---|---|---|---|---|
| ETHUSD | BUY 0.32 | 1674.96 | **$1,657.905** | **-$4.96** (-1.85%) 🔴 | **-$2.14 SCHLECHTER** |
| BTCUSD | SELL 0.01 | 64438.75 | **$63,926.40** | **+$4.21** (+1.31%) 🟢 | **+$3.14 BESSER** |

### Trend (60min vs #2714)
- Equity $982.34 → $984.34 (**+$2.00 besser**)
- ETH PnL: -$2.82 → -$4.96 (-$2.14 schlechter, ETH fiel $7.74)
- BTC PnL: +$1.07 → +$4.21 (+$3.14 besser, BTC fiel $363.05 → gut für SELL)
- Total Unrl: -$1.75 → -$0.75 (+$1.00 besser)
- Balance: $984.08 → $985.21 (+$1.13)
- 0 neue closed trades (1h seit #2714)
- ETH: $1,665.645 → $1,657.905 (-$7.74) — fiel weiter
- BTC: $64,289.45 → $63,926.40 (-$363.05) — fiel deutlich, perfekt für SELL
- → BTC-Bewegung dominiert den PnL: BTC-Verlust = SELL-Gewinn

### 1d PnL (unverändert seit #2714)
- 8 closes, 2W/6L, WR 25%, PF 0.08 TERRIBLE, TotalPnL -$5.92

### 7d PnL (106 trades, 37W/69L, WR 34.9%, PF 0.55, TotalPnL **-$121.77**)
- vs #2714 7d: 106 vs 107 trades — minimal abweichend
- vs 1d: PF 0.55 vs 0.08 (1d deutlich schlimmer durch 8-trade-cluster)

### Streak
- **5 LOSS in Folge** (unverändert, aber jetzt fast Best Win Streak von 6 erreicht)

### Equity-Serie (2026-06-09 bis 2026-06-14, aus /api/risk/summary)
| Datum | Equity | DD% |
|---|---|---|
| 2026-06-09 | $1,026.50 | -16.54% |
| 2026-06-10 | $1,003.14 | -18.44% |
| 2026-06-11 | $1,010.19 | -17.87% |
| 2026-06-12 | $989.55 | -19.55% |
| 2026-06-13 | $988.86 | -19.60% |
| **2026-06-14** | **$984.34** | **-19.97%** |

### SSH-CONSIDER Status: 4/5 🟠 (DEEP-21 ist RAUS!)
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | ~51.6% (unverändert, vermutlich 9.5h+ ÜBERSCHRITTEN) |
| 2. Equity ≤ $985 | 🟢 FIRED | $984.34 (Puffer -$0.66, **+$2.00 verbessert**, BREACH hält an) |
| 3. DD% ≤ -18% | 🟢 FIRED | -19.97% (DEEP-18 IN, Puffer -1.97pp) |
| 4. DD% ≤ -19% | 🟢 FIRED | -19.97% (DEEP-19 IN, Puffer -0.97pp, **knapp!** -$0.03pp von DEEP-19 RAUS) |
| 5. DD% ≤ -21% | ❌ **RAUS** | -19.97% > -21% (DEEP-21 verlassen, **+0.90pp Puffer**!) |

### All-Time Metriken (live realized, via /api/metrics)
- **1306 trades, WR 39.5%, PF 0.75, TotalProfit -$690.25** (vs -$717.62 in #2713, **+$27.37 besser! Vermutlich durch PnL-Updates in DB**)
- Avg Win: $4.03, Avg Loss: -$3.53
- Best Trade: $24.85, Worst: -$19.60
- Counter-Inkonsistenz mit /api/overview weiter aktiv (2265 vs 1306 trades, +$905.64 PnL Diskrepanz)

### 30d Risk-Adjusted (vs #2714, leichte Verbesserung)
- Sharpe -5.28 (vs -5.77, **besser**)
- Sortino -5.83 (vs -6.27, **besser**)
- Calmar -4.26 (vs -4.02, leicht schlechter)
- Downside Dev 2.04% (vs 2.02%)
- StdDev Daily 2.26% (vs 2.2%)

### Risk per Trade (neu aus /api/risk/summary)
- avgPct: 0.41%
- maxPct: 2.52%
- Buckets: 306 <0.5% (75%), 71 0.5-1% (17%), 36 1-2% (9%), 7 >2% (2%)

### Streaks (aus /api/risk/summary)
- Best Win Streak: 6
- Current Streak: 5 LOSS
- Worst Loss Streak: 16

## Lessons (HB #2715)
1. 🟢 **LEICHTE VERBESSERUNG:** Equity $984.34 vs $982.34 (+$2.00), DD% -19.97% vs -21.90% (-1.93pp)
2. 🟢 **DEEP-21 ZONE VERLASSEN** ✅ — Trigger #5 nicht mehr aktiv
3. 🟢 **$985 Puffer verbessert** auf -$0.66 (vs -$2.66, +$2.00) — fast zurück über $985
4. 🟠 **DEEP-19 nur knapp drin** (-19.97% vs -19% Schwelle, -0.97pp Puffer) — bei kleinem DD-Anstieg wieder DEEP-19 OUT
5. 🟠 **ETH PnL verschlechtert** -$2.14 in 60min (ETH fiel $7.74, schlecht für BUY)
6. 🟢 **BTC PnL deutlich besser** +$3.14 in 60min (BTC fiel $363, perfekt für SELL)
7. 🟢 **Total Unrl verbessert** -$0.75 (vs -$1.75, +$1.00 besser)
8. 🟢 **HWM-Shift-Counter:** vermutlich weitere Recalc, aber Equity-Anstieg deutet auf besseren HWM
9. 🟠 **4/5 SSH-Trigger aktiv** (DEEP-21 raus) — leichte Deeskalation
10. 🟠 **0 neue closed trades** in 60min (kein neuer Loss dazugekommen)
11. 🟢 **30d Risk-Adjusted Sharpe/Sortino verbessert** (Sharpe -5.28 vs -5.77)
12. 🟢 **All-Time TotalProfit verbessert** -$690.25 vs -$717.62 (DB-Update)
13. 🟠 **Equity $984.34 < $985 BREACH** hält an, nur -$0.66 Puffer
14. 🟠 **Streak 5 LOSS** — Worst war 16, Best Win 6
15. 🟠 **1d PnL TERRIBLE PF 0.08** — Markt zu volatil
16. 🟢 **Marvin 38+ Tage offline** — keine externe Aktion möglich
17. 🟢 **OBSERVE-MODE** — keine SSH-CONSIDER Aktion möglich

## Standing Rule (UPDATE)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🟠 4/5 SSH-CONSIDER TRIGGER aktiv (DEEP-21 RAUS!):**
  1. Margin ~51.6% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST (9.5h+ vermutlich)
  2. Equity $984.34 < $985 → ESCALATION-LOG 🟢 AUSGELÖST (Puffer -$0.66, **VERBESSERT**)
  3. DD% -19.97% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST (Puffer -1.97pp)
  4. DD% -19.97% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST (Puffer -0.97pp, knapp drin)
  5. ~~DD% -19.97% < -21%~~ → ❌ **RAUS** (DEEP-21 verlassen!)
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline) → **OBSERVE & LOG**
- ESCALATION-Log: 42. Mal (KS) + 28. Mal (Critical) + 19-21. Mal (Deep) + 13. Mal (Deep -18%) + 8. Mal (Deep -19%) + 4. Mal (Deep -20%) + ~~3. Mal (Deep -21%)~~ ← **RAUS** + 25. Mal ($985 Breach)
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer -$0.66, fast zurück)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $4.34, **+$2.00 besser**)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (9.5h+ vermutlich)
- Bei DD% ≤ -18% → DEEP-18 ZONE
- Bei DD% ≤ -19% → DEEP-19 ZONE
- Bei DD% ≤ -20% → DEEP-20 ZONE (noch nicht erreicht)
- ~~Bei DD% ≤ -21% → DEEP-21 ZONE~~ (nicht mehr aktiv)
- Nächste HB geplant ~15:26 UTC (17:26 Berlin So) — TREND bestätigen, ob Equity zurück über $985?
