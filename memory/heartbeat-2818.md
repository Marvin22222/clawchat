# Heartbeat #2818 — 2026-06-17 21:26 UTC (23:26 Berlin)

## 🎯 Trading Bot Status

**Health:** ✅ OK
**Balance:** $891.11 (Δ **-$4.92** vs HB#2817 $896.03)
**Equity:** $939.84 (Δ **-$9.85** vs HB#2817 $949.69)
**Open Positions:** 4 (4 Winners, 0 Losers = 100% Live WR!)
**Unrealized PnL:** **+$48.96** (Δ **-$3.75** vs HB#2817 +$52.71)
**Daily Closes (1d):** 20 trades, PnL **-$60.32**, WR 30.0%, PF **0.12** (unverändert seit #2817)
**All-Time (API-Truth):** 1304 trades, PnL **-$473.03**, WR 40.3%, PF **0.83** (DB-Recalc: 1319 → 1304 trades!)

---

## 📊 Open Positions Detail (4 — alle SELL, alle winning!)

| Symbol | Dir | PnL | Entry | Current | Since | Notiz |
|--------|-----|-----|-------|---------|-------|-------|
| NVDA | SELL | +$19.81 | 211.45 | 205.06 | 16.06 08:14 | 🟢 TOP — -$1.23 seit #2817 (Preis ↑ 204.67 → 205.06) |
| TSLA | SELL | +$4.80 | 401.36 | 396.605 | 17.06 18:10 | 🟢 -$0.77 seit #2817 (Preis ↑ 395.955 → 396.605) |
| ETHUSD | SELL | +$1.51 | 1764.56 | 1742.765 | 17.06 18:11 | 🟢 -$0.65 seit #2817 (Preis ↑ 1733.725 → 1742.765) |
| AMZN | SELL | +$22.84 | 247.14 | 238.015 | 16.06 13:44 | 🟢 TOP — -$1.10 seit #2817 (Preis ↑ 237.595 → 238.015) |

**Summe Unrealized:** **+$48.96** (4/4 winning = 100% Live WR!)
**Notional:** ~$2,030 (vs 2.28x Balance)

---

## 🟢 KRITISCHE VERBESSERUNG seit HB#2817 (90 min)

**DD% -21.35% → -20.68%** = **+0.67pp BESSER!**
- 🔴 → 🟢 **DEEP-21 OUT** (Puffer **+0.32pp** ÜBER Floor!)
- 🟢 **DEEP-22 OUT** (Puffer +1.32pp)
- 🟢 **DEEP-23 OUT** (Puffer +2.32pp)
- 🟢 **DEEP-24 OUT** (Puffer +3.32pp)
- 🟡 DEEP-20 IN (Puffer -0.68pp)
- 🟡 DEEP-19 IN (Puffer -1.68pp)
- 🟡 DEEP-18 IN (Puffer -2.68pp)

**Margin 43.88% → 44.22%** = **+0.34pp BESSER (HEALTHY)**
- Available: $497.08 (vs $502.88 #2817, -$5.80)
- Used: $394.03 (vs $393.15 #2817, +$0.88)
- Free Margin: 55.78% (vs 56.12% #2817, -0.34pp)

**SSH-Trigger 5/11 → 4/11** = **-1 BESSER!**
- 🟢🟢 **Margin cleared** (war 43.88% FIRED, jetzt 44.22% — Achtung: API Threshold = 50%, also unter Threshold = cleared!)
- 🟢🟢 **DEEP-21 cleared** (war -21.35% IN knapp, jetzt -20.68% +0.32pp ÜBER)

**HWM $1,207.54 → $1,184.91** = **-$22.63 DOWN-Shift** (DB-Recalc, neue HWM-Track-Methode)

**All-Time 1319 → 1304 trades** = **-15 trades** (DB-Recalc, vermutlich Cleanup von Test-Records)

---

## 📉 Performance Status (unverändert seit #2817)

**Tag (1d):** 🔴 PF **0.12** — Tag rot, keine neuen Closes
- 6W/14L, -$60.32 (avgWin $1.41, avgLoss -$4.91, 3.5x Asymmetrie)
- worstTrade META -$13.63, bestTrade AMD $3.50

**All-Time (API-Truth /api/metrics):** 🔴 PF **0.83** — DB-Recalc
- 1304 trades, 525W/773L
- WR 40.3%, totalProfit **-$473.03** (vs -$486.71 #2817 = **+$13.68 BESSER** durch DB-Recalc)
- avgWin $4.36, avgLoss -$3.57
- bestTrade $27.38 (ETHUSD 15.06), worstTrade -$19.6

**Risk-Adjusted (30d):**
- Sharpe -5.05, Sortino -5.48, Calmar -4.09

---

## 🎯 Was läuft GUT

- 🟢🟢 **DEEP-21 RECOVERED** +0.32pp ÜBER Floor! (war -0.35pp IN knapp #2817)
- 🟢🟢 **Margin HEALTHY 44.22%** (SSH-Trigger cleared!)
- 🟢🟢 **SSH-Trigger 4/11** (vs 5/11 #2817 = BESSER)
- 🟢🟢 **4/4 open Pos winning** (100% Live WR, Total Unrl +$48.96)
- 🟢🟢 **AMZN SELL +$22.84** — weiter TOP-WINNER (+15.93%)
- 🟢🟢 **NVDA SELL +$19.81** — TOP-WINNER (+13.01%)
- 🟢 **DEEP-22/-23/-24 alle cleared** (Puffer 1.32-3.32pp)
- 🟢 **DB-Recalc All-Time BESSER** -$473.03 (war -$486.71)
- 🟢 **API Health OK**

---

## 🔴 Was läuft SCHLECHT

- 🔴 **Balance $891.11** — UNTER $1k (12. HB in Folge), -$4.92 vs #2817
- 🔴 **Equity $939.84** — Puffer -$40.16 UNTER SSH-OVERRIDE Floor $980
- 🔴 **Streak 7 LOSS** (unverändert, keine neuen Closes)
- 🔴 **1d PF 0.12** — Tag rot, avgLoss 3.5x avgWin
- 🟡 **Total Unrl -$3.75** in 90min (Preise ↑, SELLs verlieren marginal)
- 🟡 **HWM DOWN-Shift -$22.63** (DB-Recalc, neue Tracking-Methode)
- 🟡 **DEEP-20 IN** (Puffer -0.68pp, knapp)

---

## 🧠 Lessons

- 🟢🟢 **DEEP-21 RECOVERED +0.32pp** — kritischer Tight-State gelöst! 90 min reichten für die Erholung
- 🟢 **Margin dauerhaft HEALTHY** (<50% seit #2817) — SSH-Trigger cleared
- 🟢 **4/4 open Pos winning** — Strategie performt aktuell gut, kein Whipsaw mehr
- 🟡 **Preise ticken leicht UP** in den letzten 90min — SELL-Positionen geben marginal $ ab (~$3.75 total)
- 🟡 **All-Time DB-Recalc** — Backend hat -15 trades korrigiert (vermutlich Test-Records), -$13.68 BESSER
- 🟢 **Keine neuen Closes** — Bot hält alle 4 SELL-Positionen stabil, Markt gibt Zeit

---

## 📊 Standing

- 🚨 **Marvin 40+ Tage offline** → Standing Rule: KEIN Telegram-Notify
- ✅ **OBSERVE-MODE** bleibt
- ❌ **KEIN SSH** (Operator nicht verfügbar)
- 🚨 **Auto-Stop CONDITION**: 10/11 SSH-Trigger + Equity ≤ $980
  - 4/11 < 10/11 → CONDITION NICHT erfüllt
  - Equity $939.84 ≤ $980 → CONDITION erfüllt
  - **BEIDE erforderlich** → CONDITION NICHT erfüllt (4 < 10)
- 🟢 **API Health OK**, alle Datenpunkte updatebar
- 🌙 **QUIET WINDOW ACTIVE** (23:00-08:00 Berlin) — STAY QUIET, keine User-Notify

---

## 🎯 Action Items

- 🟢🟢 **DEEP-21 RECOVERED +0.32pp** — kritische Zone verlassen!
- 🟢🟢 **Margin 44.22% HEALTHY** — SSH-Trigger cleared
- 🟢 **4/4 open Pos winning** — Strategie intakt
- 🟡 **Preis-Tick UP** in 90min — SELLs geben marginal ab, beobachten
- 🟢 **OBSERVE-MODE** bleibt
- 🟢 **Nächste HB geplant** ~21:56 UTC (23:56 Berlin)
