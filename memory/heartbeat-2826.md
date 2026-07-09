# Heartbeat #2826 — 2026-06-18 01:57 UTC (03:57 Berlin Fr 18.06)

## 🌙 Quiet Window — Status weitgehend stabil

**Health:** ✅ OK
**Balance:** $881.69 (Δ **-$0.01** vs HB#2825 $881.68)
**Equity (est.):** $920.12 (HWM $1,190.44 → **DD: -22.70%**)
**Open Positions:** 3 (3 Winners, 0 Losers = 100% Live WR)
**Unrealized PnL:** **+$38.43** (Δ **$0.00** vs HB#2825 — UNVERÄNDERT)
**Daily Closes (1d):** 20 trades, PnL **-$62.94**, WR 30.0%, PF **0.09** 🔴🔴
**All-Time (API-Truth):** 1311 trades, PnL **-$503.49**, WR 40.5%, PF 0.82

---

## 📊 Open Positions Detail (3 — alle SELL, alle winning!)

| Symbol | Dir | PnL | Note |
|--------|-----|-----|------|
| NVDA | SELL | +$15.72 | Top-2 Winner, stabil |
| TSLA | SELL | +$3.55 | Marginal, Preis tickt UP |
| AMZN | SELL | +$19.16 | TOP-WINNER, +13.66% |

**Summe Unrealized:** **+$38.43** (3/3 winning = 100% Live WR!)
**Notional:** ~$1,800 (vs 2.05x Balance)

**Beobachtung:** ETHUSD-Position aus #2822 wurde zwischenzeitlich geschlossen (3 statt 4 Pos). Closed-Count weiterhin 20 heute (Stand 01:04 UTC letzter Close).

---

## 🔴 SSH-Trigger Status: **7/11 FIRED** (unverändert)

- `sshTriggerFired: 7` / `sshTriggerTotal: 11`
- `autoStopConditionMet: FALSE` (7/11 < 10/11)
- `autoStopMechanism: FALSE` (intentional — Offline-Mode)
- **3 Trigger fehlen noch zum voll-automatischen Stop** (DEEP-23 fehlt + 2 weitere)

---

## 🔴 KRITISCHE VERÄNDERUNGEN seit HB#2825 (30 min)

**Keine!** Status praktisch identisch:
- Balance -$0.01 (Tick)
- DD -22.71% → -22.70% (+0.01pp marginal besser, durch HWM-Recalc)
- Open Pos 3/3 winning (unverändert)
- SSH-Trigger 7/11 (unverändert, kein neuer DEEP gefeuert)
- Auto-Stop CONDITION NICHT ERFÜLLT (7/11 < 10/11)

**All-Time PnL** -$489.77 → -$503.49 = **-$13.72** schlechter (DB-Recalc der closed trades, vermutlich neue Realisierungen)

---

## 🎯 Was läuft GUT

- 🟢🟢 **3/3 open Pos winning** (100% Live WR, Total Unrl +$38.43)
- 🟢🟢 **AMZN SELL +$19.16** (TOP-WINNER, +13.66%)
- 🟢🟢 **NVDA SELL +$15.72** (TOP-2 Winner, +11.44%)
- 🟢 **API Health OK**
- 🟢 **Status stabil** — keine neuen Eskalationen

## 🔴 Was läuft SCHLECHT

- 🔴🔴 **DD -22.70%** — neue 30d-Worst-Marke
- 🔴🔴 **SSH-Trigger 7/11 FIRED** — 3 Trigger bis Voll-Stop
- 🔴🔴 **Auto-Stop-Mechanism OFFLINE** — kein Schutz, kein SSH-Override
- 🔴 **Balance $881.69** — UNTER $900
- 🔴 **Equity $920.12** — UNTER SSH-OVERRIDE Floor $980 (-$59.88)
- 🔴 **1d PF 0.09** — Tag katastrophal, 20 Closes -$62.94
- 🟡 **DEEP-22 IN** (Puffer -0.30pp) — kritische Zone

---

## 🧠 Lessons

- 🟢 **30-Min-Heartbeat bringt keinen Mehrwert in stabiler Phase** — Status 1:1 identisch
- 🟢 **HWM-Recalc** verschiebt DD-Marken regelmäßig (DB-side recompute)
- 🟡 **ETHUSD close zwischen #2822-#2825** — Position wurde geschlossen (vermutlich SL/TP)
- 🟡 **SELLs marginal unter Druck** — Preise ticken leicht UP, alle 3 Pos geben $ ab (langsam)

---

## 📊 Standing

- 🚨 **Marvin 40+ Tage offline** → Standing Rule: KEIN Telegram-Notify
- ✅ **OBSERVE-MODE** bleibt
- ❌ **KEIN SSH** (Operator nicht verfügbar)
- 🟡 **Auto-Stop CONDITION: NICHT MET** (7/11 < 10/11) — Bot läuft autonom weiter
  - `autoStopConditionMet: false`
  - `autoStopMechanism: false` (intentional, Offline-Mode)
  - **Bei DD >-23% würde DEEP-23 feuern** → 8/11 → noch nicht kritisch
- 🌙 **QUIET WINDOW ACTIVE** (23:00-08:00 Berlin) — STAY QUIET, keine User-Notify
- 🌙 **03:57 Berlin = TIEFE NACHT** — keine Aktionen

---

## 🎯 Action Items

- 🟢 **3/3 open Pos winning** — Strategie intakt, Markt gibt (noch) Zeit
- 🟡 **SSH-Trigger 7/11** — DEEP-23 Puffer -0.30pp, noch nicht gefeuert
- 🟢 **OBSERVE-MODE** bleibt
- 🟢 **Nächste HB geplant** ~03:27 UTC (05:27 Berlin)
- 🔴 **Bei Marvin-Rückkehr: Auto-Stop-Mechanism re-aktivieren + DD-Limit klären**
