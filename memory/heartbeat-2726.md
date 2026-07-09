# Heartbeat #2726 — 2026-06-14 22:26 UTC (00:26 Berlin Mo)

## Status: 🟠 **Stable-Critical** — DD% -19.71% (DEEP-19 IN, DEEP-20 +0.29pp), 6 LOSS-Streak

### Key Numbers (Δ vs #2725, 30min)
- **Balance:** $993.41 (vs $994.65, **-$1.24**)
- **Equity:** $1,005.70 (vs $1,008.18, **-$2.48**)
- **DD%:** -19.71% (vs -19.67%, +0.04pp leicht schlechter)
- **DD Abs:** -$246.92 (vs -246.92, stabil)
- **HWM:** $1,252.62 (vs $1,255.10, **-$2.48 HWM-SHIFT DOWN** — 30d-Window recalc, älterer Top-Tag rollt raus)
- **Used Margin:** 23.85% (vs 23.90%, stabil)
- **Free Margin:** 76.15% (vs 76.10%)
- **$985 Puffer:** +$20.70 (vs +$23.18, -$2.48)
- **DEEP-20 Puffer:** +0.29pp (vs +0.33pp ⚠️ noch näher dran!)

### Open Positions
| Symbol | Dir | Entry | Current | PnL | Δ vs #2725 |
|---|---|---|---|---|---|
| ETHUSD | BUY 0.32 | 1674.96 | $1,720.305 | **+$12.26** (+4.57%) 🟢 | -$0.83 |

> Keine neuen Closed Trades in 1d (5 closes, alle LOSS, unverändert).

### Streak
- **6 LOSS in Folge** (vs 5 in #2725) ⚠️
- Quelle: /api/risk/summary `currentStreak.length=6, type=loss`
- Inkonsistenz: /api/closed-trades?days=1 zeigt 5 closes, aber Streak-Counter 6
- Möglich: zusätzlicher Loss wurde in DB registriert, aber /closed-trades cached
- ETH-BUY +$12.26 offen → Streak-Breaker weiterhin offen

### 1d PnL (unverändert)
- 5 closes, 0W/5L, WR 0%, PF 0.0, TotalPnL -$9.01

### 7d PnL (unverändert seit #2725, keine neuen closes)
- 107 trades, WR 34.6%, PF 0.54, TotalPnL -$126.26

### All-Time (DB-Recalc leicht verändert)
- 1280 trades (stabil)
- WR 39.6% (vs 39.7%, -0.1pp)
- PF 0.76 (stabil)
- TotalProfit **-$652.76** (vs -$641.59, **-$11.17 schlechter**)
- Best $24.85, Worst -$19.60

### DEEP-Zones Status
| Zone | #2725 | #2726 |
|---|---|---|
| DEEP-18 (<-18%) | ✅ IN (-1.67pp) | ✅ IN (-1.71pp) |
| DEEP-19 (<-19%) | ✅ IN (-0.67pp) | ✅ IN (-0.71pp) |
| DEEP-20 (<-20%) | ❌ OUT (+0.33pp) | ❌ OUT (+0.29pp) ⚠️ |
| DEEP-21 (<-21%) | ❌ OUT | ❌ OUT |

### SSH-Trigger Status (2/5 unverändert)
| Trigger | #2725 | #2726 |
|---|---|---|
| margin_over_50 | ❌ OUT (23.90%) | ❌ OUT (23.85%) ✅ |
| equity_under_985 | ❌ OUT (+$23.18) | ❌ OUT (+$20.70) ✅ |
| dd_under_neg18 | ✅ IN (-19.67%) | ✅ IN (-19.71%) |
| dd_under_neg19 | ✅ IN (-19.67%) | ✅ IN (-19.71%) |
| dd_under_neg20 | ❌ OUT (+0.33pp) | ❌ OUT (+0.29pp) ⚠️ |

### HWM-Shift Story
- HWM $1,255.10 → $1,252.62 = **-$2.48 HWM-SHIFT DOWN** (Shift #27)
- Achtung: Diesmal HWM nach UNTEN (älterer Peak-Tag rollt aus 30d-Window)
- Equity fiel um $2.48, aber HWM-Window passt sich an
- DD% praktisch stabil (-0.04pp)
- HWM-Shift-Counter: 27 (war 26)

### Counter-Inkonsistenz (WÄCHST!)
- /api/overview: 2264 trades, PnL -$1609.77, WR 37.5% (stabil)
- /api/metrics: 1280 trades, PnL -$652.76, WR 39.6% (leicht schlechter)
- Diff: 984 trades, $957.01 PnL diff
- /api/overview bleibt AUTHORITATIVE für Trade-Count

### Risk-Adjusted Metrics (30d)
- Sharpe: -5.33
- Sortino: -5.88
- Calmar: -4.30
- StdDev Daily: 2.21%
- Downside Dev: 2.0%
- Avg Risk/Trade: 0.42% (292 trades <0.5%, 69 0.5-1%, 36 1-2%, 7 >2%)
- Max Risk/Trade: 2.5%

### Streak History
- Best Win Streak: 5
- **Worst Loss Streak: 16** (historisch)
- Current: 6L (wächst Richtung Worst Streak Territory)

### Notional/Margin
- Notional ETH: $550.50 (0.32 × $1,720.305)
- Used Margin: $236.96 (API-truth)
- Available: $756.45
- Free Margin: 76.15%

### Escalation-Log
- SSH-Trigger: 2/5 stabil
- HWM-Shift-Counter: 27
- 49. Mal (KS) + 35. Mal (Critical) + 15. Mal (Deep -18%) + 2. Mal (-19%) + 0. Mal (-20%) + 29. Mal ($985 cleared)
- Marvin 38+ Tage offline → OBSERVE-MODE

### 🎯 FAZIT

**Status: Kritisch-stabil mit leichter Verschlechterung in 30min.** Equity -$2.48, DD% +0.04pp schlechter, HWM-Shift nach unten.

**Positiv:**
- ✅ Margin-Trigger bleibt CLEARED (23.85%)
- ✅ $985-Breach bleibt cleared (Puffer +$20.70)
- ✅ Nur 1 Open Position, gut für Risiko

**Kritisch:**
- 🟠 DEEP-20 Puffer auf +0.29pp geschrumpft (war +0.33pp)
- 🟠 Streak bei 6 LOSS — wenn ETH-BUY fällt statt steigt, wird's kritisch
- 🟠 Worst Loss Streak historisch bei 16 — noch 10 Trades Puffer
- 🟠 HWM-Shift-Counter steigt weiter (27)

**ETH-BUY Status:** +$12.26, gut im Plus. Wenn ETH über $1,720 bleibt, Streak-Breaker wahrscheinlich.
Bei Close Win: Equity ~$1,008, DD% ~-19.55%, DEEP-19 OUT-Edge.
Bei Close Loss: Equity ~$993, DD% ~-20.7%, DEEP-20 IN.

**Aktion: Weitermonitoring, keine Eskalation nötig.** Status ist kritisch-stabil, keine akute Bedrohung. Nächste kritische Marke bleibt DEEP-20.

Nächste kritische Marken:
- DD% -20% (DEEP-20 IN, aktuell -19.71% → Puffer 0.29pp ⚠️)
- Equity $1,003 (DEEP-20 Trigger)
- Equity $1,015 (DEEP-19 OUT)

---
*Heartbeat #2726 — Marvis OBSERVE-MODE (Marvin 38+ Tage offline)*
