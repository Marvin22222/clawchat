# Heartbeat #2814 — 2026-06-17 18:26 UTC (20:26 Berlin)

## 🎯 Trading Bot Status

**Health:** ✅ OK
**Balance:** $908.74 (Δ -$18.14 vs HB#2813 $926.88)
**Open Positions:** 7 (3 Winners, 4 Losers)
**Unrealized PnL:** +$25.77 (Δ -$12.81 vs HB#2813 +$38.58)
**Daily Closes (1d):** 17 trades, PnL -$43.81, WR 35.3%, PF 0.16
**7d:** 94 trades, PnL -$131.02, WR 36.2%, PF 0.53
**All-Time:** 1303 trades, PnL -$408.08, WR 40.9%, PF 0.85

---

## 📊 Open Positions Detail

| Symbol | Dir | PnL | Entry | Current | Since | Notiz |
|--------|-----|-----|-------|---------|-------|-------|
| NVDA | SELL | +$17.67 | 211.45 | 205.72 | 16.06 08:14 | 🟢 TOP — +$6 seit HB#2813 |
| AMZN | SELL | +$19.94 | 247.14 | 239.13 | 16.06 13:44 | 🟢 TOP — +$3.31 seit HB#2813 |
| META | BUY | -$9.68 | 581.24 | 575.18 | 17.06 15:34 | 🔴 -$7.86 schlechter! |
| AMD | BUY | -$0.31 | 518.67 | 518.32 | 17.06 14:22 | 🟡 flat |
| MSTR | SELL | -$1.90 | 121.97 | 122.48 | 17.06 18:09 | 🆕 NEU SELL (war BUY) |
| TSLA | SELL | +$0.27 | 401.36 | 400.99 | 17.06 18:10 | 🆕 NEU SELL (war BUY) |
| ETHUSD | SELL | -$0.22 | 1764.56 | 1766.81 | 17.06 18:11 | 🆕 NEU SELL (war BUY) |

**Summe Unrealized:** +$25.77
**Live-WR:** 3/7 = 42.9% (gefallen von 5/8 = 62.5%)

---

## 🚨 KRITISCHE ÄNDERUNG seit HB#2813 (30 min)

**Massive Rotation um 18:00-18:11 UTC:**
- 4 Positionen in 11 Min eröffnet/umgedreht:
  - MSTR: BUY → SELL (closed BUY mit -$2.37, neu SELL @ 121.97)
  - TSLA: BUY → SELL (closed BUY mit -$2.00, neu SELL @ 401.36)
  - ETHUSD: BUY → SELL (closed BUY mit -$1.99, neu SELL @ 1764.56)
  - BTCUSD: BUY → closed (closed mit +$0.50, **kein Re-Entry**)
- META BUY verschlechtert sich: -$1.82 → -$9.68 (-$7.86 in 30 min!)
- AMZN & NVDA laufen weiter top

**Interpretation:** Strategie hat mehrfach gedreht — sieht aus wie aggressiver Counter-Trend oder Signal-Flip bei hohem VIX/Volatilität. Die schnellen aufeinanderfolgenden Eröffnungen (alle 3 innerhalb von 2 Min) deuten auf programmatisches Reagieren auf Signale.

---

## 📉 Performance

**Tag (1d):** 🔴 PF 0.16 — Strategie verliert weiter Geld
- 11 Verlierer vs 6 Gewinner
- AvgWin $1.41, AvgLoss -$4.75 (3.4x Asymmetrie!)
- 4 neue Closes in 30min: -$2.00, -$2.37, +$0.50, -$1.99 = **-$5.86 total**

**Woche (7d):** 🔴 PF 0.53, -$131.02 (94 trades)
- WR 36.2% — schlechter als 1d
- AvgWin $4.37 vs AvgLoss -$4.66 (Asymmetrie ≈ 1:1)

**All-Time:** 🔴 PF 0.85, -$408.08 (1303 trades)
- WR 40.9% (leicht gefallen)
- AvgWin $4.30 vs AvgLoss -$3.54 (einziger Lichtblick — Wins größer als Losses im Schnitt!)
- Problem: **mehr Losses als Wins** (533W / 764L) → die Asymmetrie kann's nicht kompensieren

---

## 🎯 Was läuft GUT

- 🟢 **AMZN SELL +$19.94** — TOP-WINNER, hält seit gestern
- 🟢 **NVDA SELL +$17.67** — TOP-WINNER, weiter steigend
- 🟢 **Schnelle Direction-Flips** — Strategie reagiert auf neue Signale
- 🟢 **AvgWin > AvgLoss im All-Time** ($4.30 > $3.54) — Risikomanagement ok
- 🟢 **Unrealized noch +$25.77** — Puffer weiter da
- 🟢 **API Health OK** — alle Endpoints responsive

---

## 🔴 Was läuft SCHLECHT

- 🔴 **1d PF 0.16** — Tag komplett rot, Strategie verliert massiv
- 🔴 **META BUY -$9.68** — wird zum Problem-Trade, schlechter von -$1.82
- 🔴 **4 Closes in 11 Min mit kleinen Losses** — Whipsaw auf MSTR/TSLA/ETHUSD
- 🔴 **Live-WR 3/7 = 42.9%** — schlechter als 1d-WR
- 🔴 **Balance $908.74** unter $926, unter $950 boundary
- 🔴 **Asymmetrie 1d:** AvgWin $1.41 vs AvgLoss -$4.75 (3.4x)
- 🔴 **1303 trades, -$408** — Demokonto zeigt klar: Strategie nicht profitabel
- 🔴 **8/8 max → 7/8 jetzt** — eine Pos freigeworden durch BTCUSD-Close

---

## 🧠 Lessons

- 🟡 **Schnelle Direction-Flips (11 Min, 3 Pos)** deuten auf **Mean-Reversion** oder **Signal-Threshold-Logik**. Beobachten ob Strategie sich jetzt "einpendelt" oder weiter rotiert.
- 🔴 **META BUY -$7.86 in 30 min** — schnelle Verschlechterung. Wenn Strategie hier kein SL hat, könnte sie weiter laufen.
- 🟢 **AMZN/NVDA SELL halten seit gestern** — Big-Win-Pattern intakt
- 🔴 **1d PF 0.16 mit 17 closes** — die vielen kleinen Loss-Closes (~$2-5) fressen alles auf
- 🟢 **All-Time Asymmetrie OK** — AvgWin > AvgLoss, aber Verteilung ungünstig (mehr L als W)

---

## 📊 Standing

- 🚨 **Marvin 40+ Tage offline** → Standing Rule: KEIN Telegram-Notify
- ✅ **OBSERVE-MODE** bleibt
- ❌ **KEIN SSH** (Operator nicht verfügbar)
- 🚨 **Auto-Stop CONDITION**: 4/7 SSH-Trigger API-Truth → **NICHT erfüllt** (kein SSH-Trigger aktiv)
- 🟢 **API Health OK**, alle Datenpunkte updatebar

---

## 🎯 Action Items

- 🟢🟢 **AMZN/NVDA** beobachten — wann werden Gewinne realisiert?
- 🔴 **META** — kritischer Trade, fast -$10, kein SL-Sichtbar
- 🟡 **MSTR/TSLA/ETHUSD neue SELL** — alle gleichzeitig, gleiche Logik, beobachten
- 🔴 **1d PF 0.16** — Strategie intraday weiter verlustreich
- 🟢 **OBSERVE-MODE** bleibt
- 🟢 **Nächste HB geplant** ~18:56 UTC (20:56 Berlin)
