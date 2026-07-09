# Heartbeat #2716 — 2026-06-14 15:26 UTC (17:26 Berlin So)

## Status: 🟠 STABIL-HOLD — DEEP-19 (4/5 SSH-Trigger), aber leichte Verbesserung vs #2715

### ⚠️ WICHTIG: HWM-Truth $1,230.99 (Backend Recalc!), Equity $985.34
- **Equity: $985.34** (vs $984.34 in #2715, **+$1.00 besser!**)
- **DD%: -19.96%** (vs -19.97% in #2715, **+0.01pp minimal besser**)
- **HWM (API-Truth): $1,230.99** (Backend recalc — anders als $1,226.60 #2713 oder $1,253.18 #2712)
- **DEEP-21 ZONE RAUS** ✅ (DD% -19.96% > -21%, Schwelle nicht gerissen)

### Key Numbers
- **Balance:** $985.58 (via /api/balance, +$0.37 vs $985.21 in #2715)
- **Equity:** $985.34 (vs $984.34, **+$1.00 besser**)
- **Total Unrl:** -$0.19 (vs -$0.75, **+$0.56 besser**)
- **DD%:** -19.96% (vs -19.97%, **+0.01pp minimal besser**)
- **DD Abs:** -$245.65
- **HWM:** $1,230.99 (API-Truth, Backend Recalc)
- **Margin:** 51.39% (vs ~51.6% #2715, -0.21pp BESSER, aber noch ÜBER 50% SSH-Threshold)
- **$985 Puffer:** **-$0.66** (vs -$0.66 #2715, unverändert, BREACH hält an)
- **$980 Puffer:** $5.34 (vs $4.34, +$1.00 besser)
- **$975 Puffer:** $10.34 (vs $9.34, +$1.00)
- **$970 Puffer:** $15.34 (vs $14.34, +$1.00)

### Open Positions (Δ vs #2715, 30min)
| Symbol | Dir | Entry | Current | PnL | Δ |
|---|---|---|---|---|---|
| ETHUSD | BUY 0.32 | 1674.96 | **$1,661.185** | **-$4.05** (-1.51%) 🔴 | **+$0.91 BESSER** |
| BTCUSD | SELL 0.01 | 64438.75 | **$63,967.10** | **+$3.86** (+1.20%) 🟢 | **-$0.35 SCHLECHTER** |

### Trend (30min vs #2715)
- Equity $984.34 → $985.34 (**+$1.00 besser**)
- ETH: $1,657.905 → $1,661.185 (+$3.28) — leicht erholt, gut für BUY
- BTC: $63,926.40 → $63,967.10 (+$40.70) — leicht erholt, schlecht für SELL
- ETH PnL: -$4.96 → -$4.05 (+$0.91 besser)
- BTC PnL: +$4.21 → +$3.86 (-$0.35 schlechter)
- Total Unrl: -$0.75 → -$0.19 (+$0.56 besser)
- Balance: $985.21 → $985.58 (+$0.37)
- Margin: ~51.6% → 51.39% (-0.21pp BESSER, aber ÜBER 50% SSH-Threshold)
- 0 neue closed trades (30min seit #2715)
- → ETH-Erholung dominiert leichten Equity-Anstieg

### 1d PnL (unverändert seit #2715)
- 8 closes, 2W/6L, WR 25%, PF 0.08 TERRIBLE, TotalPnL -$5.92
- Kein neuer Close in 30min

### 7d PnL (106 trades, 37W/69L, WR 34.9%, PF 0.55, TotalPnL -$121.77)
- 7d PF 0.55 (vs 1d PF 0.08) — 1d deutlich schlimmer durch 8-trade-cluster

### Streak
- **5 LOSS in Folge** (unverändert seit #2713)

### Equity-Serie (2026-06-08 bis 2026-06-14, aus /api/risk/summary — HWM $1,230.99)
| Datum | Equity | DD% |
|---|---|---|
| 2026-06-08 | $1,038.78 | -15.61% |
| 2026-06-09 | $1,027.50 | -16.53% |
| 2026-06-10 | $1,004.14 | -18.43% |
| 2026-06-11 | $1,011.19 | -17.86% |
| 2026-06-12 | $990.55 | -19.53% |
| 2026-06-13 | $989.86 | -19.59% |
| **2026-06-14** | **$985.34** | **-19.96%** |

### SSH-CONSIDER Status: 4/5 🟠 (DEEP-21 ist RAUS!)
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | 51.39% (Puffer -1.39pp, ÜBERSCHRITTEN) |
| 2. Equity ≤ $985 | 🟢 FIRED | $985.34 (Puffer -$0.66, BREACH hält an) |
| 3. DD% ≤ -18% | 🟢 FIRED | -19.96% (DEEP-18 IN, Puffer -1.96pp) |
| 4. DD% ≤ -19% | 🟢 FIRED | -19.96% (DEEP-19 IN, Puffer -0.96pp, knapp drin) |
| 5. DD% ≤ -21% | ❌ **RAUS** | -19.96% > -21% (DEEP-21 verlassen, **+1.04pp Puffer**) |

### All-Time Metriken (live realized, via /api/metrics)
- **1310 trades, WR 39.6%, PF 0.76, TotalProfit -$676.09** (vs -$690.25 #2715, **+$14.16 besser!**)
- Avg Win: $4.03, Avg Loss: -$3.52
- Best Trade: $24.85, Worst: -$19.60
- Counter-Inkonsistenz mit /api/overview weiter aktiv

### 30d Risk-Adjusted (vs #2715, stabil)
- Sharpe -5.28 (vs -5.28, stabil)
- Sortino -5.83 (vs -5.83, stabil)
- Calmar -4.26 (vs -4.26, stabil)
- Downside Dev 2.04% (stabil)
- StdDev Daily 2.26% (stabil)

### Risk per Trade (stabil)
- avgPct: 0.41%, maxPct: 2.52%
- Buckets: 306 <0.5% (75%), 71 0.5-1% (17%), 36 1-2% (9%), 7 >2% (2%)

### Streaks (aus /api/risk/summary)
- Best Win Streak: 6
- Current Streak: 5 LOSS
- Worst Loss Streak: 16

## Lessons (HB #2716)
1. 🟢 **LEICHTE VERBESSERUNG:** Equity $985.34 vs $984.34 (+$1.00), Total Unrl -$0.19 vs -$0.75
2. 🟢 **ETH erholt** +$0.91 PnL (ETH $1,657.905 → $1,661.185, +$3.28)
3. 🟠 **BTC gibt Gewinn ab** -$0.35 PnL (BTC $63,926.40 → $63,967.10, +$40.70, schlecht für SELL)
4. 🟢 **Margin fällt weiter** 51.39% (vs ~51.6% #2715) — Puffer -1.39pp, aber ÜBER 50% SSH-Threshold
5. 🟢 **$985 Puffer stabil** -$0.66 (vs -$0.66 #2715) — BREACH hält an
6. 🟢 **$980 Puffer wächst** $5.34 (vs $4.34 #2715, +$1.00)
7. 🟠 **DEEP-19 nur knapp drin** (-19.96% vs -19% Schwelle, -0.96pp Puffer) — bei Equity-Drop von 0.04pp → DEEP-19 OUT
8. 🟢 **DEEP-21 ZONE VERLASSEN** ✅ — Trigger #5 nicht mehr aktiv
9. 🟠 **0 neue closed trades** in 30min (kein neuer Loss dazugekommen)
10. 🟢 **30d Risk-Adjusted stabil** (Sharpe -5.28, Sortino -5.83, Calmar -4.26)
11. 🟢 **All-Time TotalProfit verbessert** -$676.09 vs -$690.25 (+$14.16)
12. 🟠 **Equity $985.34 < $985 BREACH** hält an, nur -$0.66 Puffer
13. 🟠 **Streak 5 LOSS** — Worst war 16, Best Win 6
14. 🟠 **1d PnL TERRIBLE PF 0.08** — Markt zu volatil
15. 🟢 **Marvin 38+ Tage offline** — keine externe Aktion möglich
16. 🟢 **OBSERVE-MODE** — keine SSH-CONSIDER Aktion möglich
17. 🟠 **HWM Backend Recalc** $1,230.99 (vs $1,226.60 #2713, $1,253.18 #2712) — Backend-Rekalibrierungen setzen sich fort
18. 🟠 **Counter 1310 trades** (vs 1306 #2715, +4 trades) — möglicherweise HWM-Recalc triggert DB-Update
19. 🟢 **TotalProfit -$676.09** — von -$690.25 auf -$676.09 = +$14.16 in 30min (DB-Update)
20. 🟠 **HWM-Inversion** weiter unklar (Backend recalc verzerrt)

## Standing Rule (UNVERÄNDERT)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🟠 4/5 SSH-CONSIDER TRIGGER aktiv (DEEP-21 RAUS!):**
  1. Margin 51.39% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST
  2. Equity $985.34 < $985 → ESCALATION-LOG 🟢 AUSGELÖST (Puffer -$0.66, BREACH hält an)
  3. DD% -19.96% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST (Puffer -1.96pp)
  4. DD% -19.96% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST (Puffer -0.96pp, knapp drin)
  5. ~~DD% -19.96% < -21%~~ → ❌ **RAUS** (DEEP-21 verlassen, +1.04pp Puffer)
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline) → **OBSERVE & LOG**
- ESCALATION-Log: 43. Mal (KS) + 29. Mal (Critical) + 20-22. Mal (Deep) + 14. Mal (Deep -18%) + 9. Mal (Deep -19%) + 5. Mal (Deep -20%) + ~~4. Mal (Deep -21%)~~ ← **RAUS** + 26. Mal ($985 Breach — Puffer -$0.66, stabil)
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer -$0.66, fast zurück)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $5.34, **+$1.00 besser**)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (51.39% ÜBERSCHRITTEN, 10.5h vermutlich)
- Bei DD% ≤ -18% → DEEP-18 ZONE
- Bei DD% ≤ -19% → DEEP-19 ZONE
- ~~Bei DD% ≤ -20% → DEEP-20 ZONE~~ (noch nicht erreicht)
- ~~Bei DD% ≤ -21% → DEEP-21 ZONE~~ (nicht mehr aktiv)
- Nächste HB geplant ~15:56 UTC (17:56 Berlin So) — TREND bestätigen, Equity-Rückkehr über $985?
