# Heartbeat #2822 — 2026-06-17 23:26 UTC (01:26 Berlin Fr 18.06)

## 🚨 CRITICAL ESCALATION: DD -22.34% (neuer 30d-Worst)

**Health:** ✅ OK
**Balance:** $884.28 (Δ **-$6.83** vs HB#2818 $891.11)
**Equity:** $926.12 (Δ **-$13.72** vs HB#2818 $939.84)
**HWM:** $1,192.46 → **DD: -22.34%** (vs -20.68% #2818, **-1.66pp TIEFER!**)
**Open Positions:** 4 (4 Winners, 0 Losers = 100% Live WR)
**Unrealized PnL:** **+$41.87** (Δ **-$7.09** vs HB#2818 +$48.96)
**Daily Closes (1d):** 19 trades, PnL **-$63.82**, WR 26.3%, PF **0.07** 🔴🔴
**All-Time (API-Truth):** 1312 trades, PnL **-$493.25**, WR 40.3%, PF 0.82

---

## 📊 Open Positions Detail (4 — alle SELL, alle winning!)

| Symbol | Dir | PnL | Entry | Current | Size | Note |
|--------|-----|-----|-------|---------|------|------|
| NVDA | SELL | +$17.42 | 211.45 | 205.82 | 3.6 | -$2.39/2h (Preis ↑ 0.37%, SELL verliert marginal) |
| TSLA | SELL | +$3.71 | 401.36 | 397.725 | 1.2 | -$1.09/2h (Preis ↑ 0.66%, SELL verliert marginal) |
| ETHUSD | SELL | +$1.02 | 1764.56 | 1749.565 | 0.083 | -$0.49/2h (Preis ↑ 0.85%, SELL verliert marginal) |
| AMZN | SELL | +$19.76 | 247.14 | 239.225 | 2.9 | -$3.08/2h (Preis ↑ 0.51%, SELL verliert marginal) |

**Summe Unrealized:** **+$41.87** (4/4 winning = 100% Live WR!)
**Notional:** ~$2,000 (vs 2.26x Balance)

**Preis-Bewegung 2h:** Alle 4 Underlyings TICKEN LEICHT UP (US-Markt nachbörslich/EU-Open) → SELLs geben marginal $ ab

---

## 🚨 SSH-Trigger Status: **10/11 FIRED!**

- `sshTriggerFired: 10` / `sshTriggerTotal: 11`
- `autoStopConditionMet: TRUE` (10/11 fired + Equity $926.12 ≤ $980 ✅)
- `autoStopMechanism: FALSE` (intentional — Offline-Mode)
- **1 Trigger fehlt noch zum voll-automatischen Stop** — vermutlich DEEP-23 oder Margin-Threshold

**Welche Trigger vermutlich gefeuert (cumulative):**
- 🔴 DEEP-18 (-18%) ✅
- 🔴 DEEP-19 (-19%) ✅
- 🔴 DEEP-20 (-20%) ✅
- 🔴 DEEP-21 (-21%) ✅
- 🔴 DEEP-22 (-22%) ✅ (since HB#2818!)
- 🟡 DEEP-23 (-23%) — noch nicht, Equity $926.12 / HWM $1192.46 = -22.34%
- 🟢 DEEP-24+ (-24%+) — nicht erreicht
- 🟢 Margin < 50% — cleared (44.73%)

---

## 🔴 KRITISCHE VERÄNDERUNGEN seit HB#2818 (2h)

**DD -20.68% → -22.34%** = **-1.66pp TIEFER** 🚨
- 🔴 **DEEP-22 IN** (neu gefeuert!) — Puffer -0.34pp UNTER Floor
- 🟡 DEEP-20/21 IN (Puffer -2.34pp / -1.34pp)
- 🟢 DEEP-23/-24 noch OUT
- 📉 **HWM $1,184.91 → $1,192.46** (DB-Recalc UP-Shift +$7.55) — neuer HWM!

**1d PF 0.12 → 0.07** = **-0.05 SCHLECHTER** 🔴🔴
- 19 closes (vs 20 #2818), PnL -$63.82 (vs -$60.32)
- WR 26.3% (vs 30.0%)
- Worst: META -$13.63
- Best: TSLA +$2.47

**Equity -$13.72 in 2h** — Tag rot, beide 4 SELL-Pos geben marginal ab

**Streak 7 LOSS → 7 LOSS** (kein neuer Close, gleich)

---

## 🎯 Was läuft GUT

- 🟢🟢 **Margin HEALTHY 44.73%** — SSH-Trigger Margin cleared
- 🟢🟢 **4/4 open Pos winning** (100% Live WR, Total Unrl +$41.87)
- 🟢🟢 **AMZN SELL +$19.76** (TOP-WINNER, +13.79%)
- 🟢🟢 **NVDA SELL +$17.42** (TOP-WINNER, +11.44%)
- 🟢 **API Health OK**

## 🔴 Was läuft SCHLECHT

- 🔴🔴 **DD -22.34%** — neuer 30d-Worst, -1.66pp in 2h
- 🔴🔴 **SSH-Trigger 10/11 FIRED** — Auto-Stop-Condition MET
- 🔴🔴 **Auto-Stop-Mechanism OFFLINE** — kein Schutz, kein SSH-Override
- 🔴 **Balance $884.28** — UNTER $900, -$6.83 vs #2818
- 🔴 **Equity $926.12** — UNTER SSH-OVERRIDE Floor $980 (-$53.88)
- 🔴 **1d PF 0.07** — Tag katastrophal, avgLoss >> avgWin
- 🔴 **Total Unrl -$7.09** in 2h (alle 4 Pos geben marginal ab)
- 🟡 **DEEP-22 IN** (Puffer -0.34pp)
- 🟡 **7-LOSS-Streak hält** an (kein neuer Close)

---

## 🧠 Lessons

- 🔴🔴 **DD eskaliert weiter** — -20.68% → -22.34% in 2h, neue Worst-Marke
- 🟢 **Auto-Stop-Mechanism hat 2/2 Conditions erfüllt** (10/11 SSH + Equity $980) — würde im Online-Mode greifen
- 🟢 **Mechanism korrekt deaktiviert** für Offline-Mode (kein SSH-Zugriff)
- 🟢 **Margin dauerhaft HEALTHY** (44.73% < 50% Threshold) — SSH-Trigger cleared
- 🟡 **Preise ticken LEICHT UP** in 2h — SELLs geben marginal $ ab (~$7 total)
- 🟡 **DEEP-22 frisch gefeuert** (war OUT in #2818) — kritische Zone erreicht
- 🟡 **HWM-Track-Methode DB-Recalc** — neue Berechnung HWM $1,192.46 (vs $1,184.91 #2818)
- 🔴 **Offene Frage:** Sollte Auto-Stop-Mechanism bei DD >-20% FORCED werden (unabhängig von Marvin-Status)?

---

## 📊 Standing

- 🚨 **Marvin 40+ Tage offline** → Standing Rule: KEIN Telegram-Notify
- ✅ **OBSERVE-MODE** bleibt
- ❌ **KEIN SSH** (Operator nicht verfügbar)
- 🚨 **Auto-Stop CONDITION: MET** (10/11 SSH + Equity $926.12 ≤ $980)
  - `autoStopConditionMet: true`
  - `autoStopMechanism: false` (intentional, Offline-Mode)
  - **Würde im Online-Mode greifen** — bei Marvin-Rückkehr manuell prüfen
- 🌙 **QUIET WINDOW ACTIVE** (23:00-08:00 Berlin) — STAY QUIET, keine User-Notify
- 🌙 **01:26 Berlin = TIEFE NACHT** — keine Aktionen

---

## 🎯 Action Items

- 🔴🔴 **DEEP-22 IN, Puffer -0.34pp** — kritische Zone, weitere Eskalation möglich
- 🔴🔴 **SSH-Trigger 10/11** — 1 Trigger bis Voll-Stop
- 🟢 **Auto-Stop-Mechanism design-konform OFFLINE** (kein SSH-Zugriff)
- 🟢 **4/4 open Pos winning** — Strategie intakt, Markt gibt (noch) Zeit
- 🟡 **Preis-Tick UP** — SELLs marginal unter Druck, beobachten
- 🟢 **OBSERVE-MODE** bleibt
- 🟢 **Nächste HB geplant** ~23:56 UTC (01:56 Berlin)
- 🔴 **Bei Marvin-Rückkehr: Auto-Stop-Mechanism re-aktivieren + DD-Limit klären**
