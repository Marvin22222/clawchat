# Heartbeat #2725 — 2026-06-14 21:56 UTC (23:56 Berlin So)

## Status: 🔴 **HWM-SHIFT ESCALATION** — DD% -19.67% (DEEP-19 IN!), SSH 2/5

### ⚠️ WICHTIG: HWM-Truth $1,255.10 (HWM-SHIFT +$36.36!)
- **Equity: $1,008.18** (vs $989.64 #2724, **+$18.54 BESSER**)
- **DD%: -19.67%** (vs -18.81% #2724, **-0.86pp SCHLECHTER** durch HWM-Shift)
- **HWM (API-Truth /api/risk/summary 30d): $1,255.10** (vs $1,218.74 #2724, **+$36.36 HWM-SHIFT**)
- **DEEP-19 NEU IN!** DEEP-20 nur noch +0.33pp Puffer (KRITISCH NAHE!)

### Key Numbers
- **Balance:** $994.65 (vs $987.63 #2724, **+$7.02 BESSER**)
- **Equity:** $1,008.18 (vs $989.64, +$18.54)
- **Total Unrl:** +$13.53 (vs +$1.80, **+$11.73 BESSER**)
- **DD%:** -19.67% (vs -18.81%, -0.86pp SCHLECHTER)
- **DD Abs:** -$246.92 (vs -$229.10, -$17.82)
- **HWM:** $1,255.10 (vs $1,218.74, +$36.36 HWM-SHIFT)
- **Used Margin:** $237.71 (vs $506.51 #2724 — API-Metrik vs Memory-Berechnung)
- **Free Margin:** 76.10% (vs 48.72% #2724)
- **$985 Puffer:** +$23.18 (vs +$4.64, **+$18.54 BESSER — BREACH CLEARED**)
- **$980 Puffer:** +$28.18
- **$975 Puffer:** +$33.18
- **$970 Puffer:** +$38.18

### Open Positions (Δ vs #2724, 1.5h)
| Symbol | Dir | Entry | Current | PnL | Δ |
|---|---|---|---|---|---|
| ETHUSD | BUY 0.32 | 1674.96 | **$1,723.295** | **+$13.09** (+4.88%) 🟢 | **+$15.73 BESSER** |

> ⚠️ BTCUSD SELL (war #2724 mit +$4.55) ist GESCHLOSSEN! -$4.49 closed um 21:39 UTC.

### Trend (1.5h vs #2724)
- Equity: $989.64 → $1,008.18 (+$18.54)
- ETH: $1,666.275 → $1,723.295 (+$57.02) — **stark erholt, gut für BUY**
- BTC: $63,887.25 → ~$64,200 (BTC SELL closed @ ~$64,150 für PnL -$4.49)
- ETH PnL: -$2.64 → +$13.09 (+$15.73 BESSER)
- BTC SELL: +$4.55 → closed -$4.49 (Total PnL-Change: -$9.04)
- 2 neue closed trades (BTC -$0.77, BTC -$4.49) → 1d PnL verschlechtert

### 🔴 SSH-Trigger Status (2/5 — DD WORSENED!)
**Vorher #2724:** 2/5 (margin_over_50 + dd_under_neg18)
**Jetzt #2725:** 2/5 (dd_under_neg18 + dd_under_neg19) — **margin CLEARED, dd19 NEU IN**

| Trigger | #2724 | #2725 |
|---|---|---|
| margin_over_50 (>50%) | ✅ IN (51.28%) | ❌ OUT (23.90%) ✅ CLEARED |
| equity_under_985 (<$985) | ❌ OUT (+$4.64) | ❌ OUT (+$23.18) ✅ |
| dd_under_neg18 (<-18%) | ✅ IN (-18.81%) | ✅ IN (-19.67%) |
| dd_under_neg19 (<-19%) | ❌ OUT (-18.81%) | ✅ IN (-19.67%) ⚠️ NEU |
| dd_under_neg20 (<-20%) | ❌ OUT | ❌ OUT (+0.33pp) ⚠️ |

> ℹ️ **Margin-Metrik-Wechsel:** /api/risk/summary nutzt "used / balance" (23.90%), nicht "notional / equity" (51.28% aus Memory-Berechnung). Authoritativ ist /api/risk/summary → margin_trigger IST CLEARED!

### DEEP-Zones Status
| Zone | #2724 | #2725 |
|---|---|---|
| DEEP-18 (<-18%) | ✅ IN (-1.67pp) | ✅ IN (-1.67pp) |
| DEEP-19 (<-19%) | ❌ OUT (+0.19pp) | ✅ IN (-0.67pp) ⚠️ NEU IN |
| DEEP-20 (<-20%) | ❌ OUT | ❌ OUT (+0.33pp) ⚠️ |
| DEEP-21 (<-21%) | ❌ OUT | ❌ OUT |

### HWM-Shift Story
- 30d-Rolling-Window-Max: $1,255.10 (war $1,218.74)
- Shift +$36.36 durch Window-Adjustment (ältere HWM-Tage fallen raus)
- **Logik:** Equity stieg um +$18.54, aber HWM stieg um +$36.36 → DD% netto -0.86pp SCHLECHTER
- DD-Berechnung mit größerem HWM = strenger, konservativer
- Equity eigentlich GESUND, aber Window-Recalc drückt DD%

### 1d PnL (5 trades, alle LOSS — TERRIBLE)
- 5 closes, 0W/5L, WR 0%, PF 0.0, TotalPnL -$9.01
- BTC -$4.49, BTC -$0.77, ETH -$0.46, ETH -$0.84, BTC -$2.45
- **Verdict: TERRIBLE (war -$4.17 in #2723, jetzt -$9.01)**

### 7d PnL (1 neuer Trade vs #2724)
- 107 trades (vs 106)
- 37W/70L, WR 34.6% (vs 34.9%, -0.3pp)
- PF 0.54 (vs 0.55, -0.01)
- TotalPnL -$126.26 (vs -$121.77, **-$4.49 SCHLECHTER**)
- Best $20.55, Worst -$14.57

### Streak
- **5 LOSS in Folge** (aus #2724)
- ETH-BUY +$13.09 offen → könnte bei Close Win die Streak beenden
- Falls ETH weiter fällt, könnte Streak auf 6 LOSS gehen

### All-Time (DB-Recalc, +172 vs #2724)
- **1280 trades** (vs 1108, **+172 trades — DB-Recalc**)
- **WR 39.7%** (vs 39.6%, +0.1pp)
- **PF 0.76** (stable)
- **TotalProfit -$641.59** (vs -$576.72, **-$64.87 SCHLECHTER** — DB-Recalc)
- Best $24.85, Worst -$19.60

### Counter-Inkonsistenz (WÄCHST WEITER!)
- /api/overview: 2264 trades, PnL -$1609.77, WR 37.5%
- /api/metrics: 1280 trades, PnL -$641.59, WR 39.7%
- Diff: 984 trades, $968.18 PnL diff (war 1156/1033 in #2724)
- Trade-Count-Annäherung: metrics 1108→1280 (+172), overview 2264 stabil
- /api/overview bleibt AUTHORITATIVE für Trade-Count

### Notional/Margin (Memory-Berechnung)
- Notional ETH: $551.45 (0.32 × $1,723.295)
- Margin Used (Memory): ~$275, Available: ~$720
- Free Margin: ~72% (Memory)
- API-truth Free Margin: 76.10%

### Escalation-Log
- SSH-Trigger: 2/5 (war 2/5 in #2724, ABER: margin→OUT, dd19→IN)
- 48. Mal (KS) + 34. Mal (Critical) + 14. Mal (Deep -18%) + 1. Mal (-19% neu) + 0. Mal (-20%) + 28. Mal ($985 Breach cleared)
- HWM-Shift-Counter: 26 (war 25 in #2724)
- Marvin 38+ Tage offline → OBSERVE-MODE, kein Telegram-Notify

### 🎯 FAZIT

**Status: Kritisch mit HWM-Shift-Verzerrung.** Die echte Equity-Lage ist GESÜND (+$18.54 in 1.5h), aber das 30d-Rolling-HWM hat sich von $1,218.74 auf $1,255.10 verschoben → DD% effektiv um 0.86pp SCHLECHTER.

**Positiv:**
- ✅ Margin-Trigger CLEARED (echte Margin 23.90%, nicht 51% wie Memory)
- ✅ $985-Breach cleared (Puffer +$23.18)
- ✅ Equity +$18.54 BESSER
- ✅ ETH-BUY +$13.09 offen — Streak-Breaker Potential
- ✅ 7d WR stabil, 7d PnL nur -$4.49 schlechter

**Kritisch:**
- 🔴 DEEP-19 IN seit heute (Puffer -0.67pp)
- 🔴 DEEP-20 nur noch +0.33pp Puffer
- 🔴 1d WR 0% (5/5 LOSS), PnL -$9.01
- 🔴 All-Time DB-Recalc zeigt -$64.87 PnL-Verschlechterung
- 🔴 HWM-Shift-Counter steigt (Backend recalc)

**Wichtig zu verstehen:**
- Equity ist eigentlich GESUND, aber 30d-Window-HWM drückt DD% nach unten
- Wenn Equity $1,020+ erreicht → DD% -18.74%, DEEP-19 OUT
- Wenn Equity $1,005 → DD% -19.92%, DEEP-20 IN

**Aktion: Weitermonitoring, keine Eskalation nötig.** Status ist kritisch-stabil, HWM-Shift macht es schlimmer als Equity-Realität.

Nächste kritische Marken:
- DD% -20% (DEEP-20 IN, aktuell -19.67% → Puffer 0.33pp ⚠️)
- Equity $1,005 (DEEP-20 Trigger)
- Equity $1,020 (DEEP-19 OUT)

---
*Heartbeat #2725 — Marvis OBSERVE-MODE (Marvin 38+ Tage offline)*
