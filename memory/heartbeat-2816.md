# Heartbeat #2816 — 2026-06-17 19:26 UTC (21:26 Berlin)

## 🎯 Trading Bot Status

**Health:** ✅ OK
**Balance:** $894.38 (Δ **-$14.36** vs HB#2814 $908.74)
**Open Positions:** 6 (3 Winners, 3 Losers)
**Unrealized PnL:** **+$43.39** (Δ **+$17.62** vs HB#2814 +$25.77)
**Daily Closes (1d):** 19 trades, PnL **-$64.35**, WR 31.6%, PF **0.12** (schlechter!)
**7d:** 97 trades, PnL **-$163.02**, WR 35.1%, PF **0.48** (vs 0.53)
**All-Time:** 1309 trades, PnL **-$458.10**, WR 40.7%, PF **0.83** (vs 0.85)

---

## 📊 Open Positions Detail

| Symbol | Dir | PnL | Entry | Current | Since | Notiz |
|--------|-----|-----|-------|---------|-------|-------|
| NVDA | SELL | +$19.65 | 211.45 | 205.11 | 16.06 08:14 | 🟢 TOP — +$1.98 seit HB#2814 |
| AMZN | SELL | +$23.45 | 247.14 | 237.78 | 16.06 13:44 | 🟢 **TOP-WINNER!** +$3.51 seit HB#2814 |
| TSLA | SELL | +$2.85 | 401.36 | 398.475 | 17.06 18:10 | 🟢 +$2.58 BESSER (war +$0.27) |
| ETHUSD | SELL | +$0.68 | 1764.56 | 1754.315 | 17.06 18:11 | 🟢 **gedreht!** (war -$0.22) |
| AMD | BUY | +$0.26 | 518.67 | 519.355 | 17.06 14:22 | 🟢 **gedreht!** (war -$0.31) |
| BTCUSD | BUY | -$3.50 | 65937.65 | 64779.35 | 17.06 18:45 | 🔴 -$2.57 schlechter |

**Summe Unrealized:** **+$43.39** (kräftig gestiegen von +$25.77!)
**Live-WR:** 3/6 = 50.0% (vs 3/7 = 42.9% in #2814)

---

## 🚨 KRITISCHE ÄNDERUNG seit HB#2814 (60 min)

**Zwei Positionen geschlossen mit Verlust:**
- 🔴 **META BUY closed @ -$13.63** (18:58:30 UTC) — 1h 24min nach Eröffnung. War -$11.61 unrealized → -$13.63 realized. Der "kritische Trade" aus #2814 hat sich manifestiert.
- 🔴 **MSTR BUY closed @ -$10.78** (19:25:09 UTC) — 41min nach Eröffnung. War der RE-ENTRY nach Whipsaw. Erneut Whipsaw-Verlust.

**Positionen verschwunden:** META, MSTR (zwei der drei "kritischen" Pos aus #2814)

**Aber:** Verbleibende 6 Pos laufen **besser**:
- ETHUSD SELL gedreht von -$0.22 → +$0.68 ✅
- AMD BUY gedreht von -$0.31 → +$0.26 ✅
- TSLA SELL deutlich besser +$0.27 → +$2.85 ✅
- AMZN/NVDA weiter top

**Net-Effekt:** Trotz -$24.41 an Realisierungsverlusten (META+MSTR) ist Unrealized um +$17.62 gestiegen — die restlichen Pos tragen den Verlust mehr als aus.

---

## 📉 Performance-Verschlechterung

**Tag (1d):** 🔴 PF **0.12** — Strategie verliert extrem
- 13 Verlierer vs 6 Gewinner
- AvgWin $1.41 vs AvgLoss **-$5.60** (4.0x Asymmetrie!)
- 2 neue Closes in 60min: META -$13.63, MSTR -$10.78 = **-$24.41 zusätzlich**
- Tag komplett rot, größter Verlust 1d: META -$13.63

**Woche (7d):** 🔴 PF **0.48** — weiter gefallen (von 0.53)
- WR 35.1% (vs 36.2% in #2814)
- AvgWin $4.37 vs AvgLoss -$4.95 (Asymmetrie ≈ 1:1)
- 63 Verluste vs 34 Gewinne — Verteilung problematisch

**All-Time:** 🔴 PF **0.83** — verschlechtert
- WR 40.7% (leicht gefallen)
- 1309 trades, **-$458.10** All-Time-Verlust
- 533W / 770L → 41% WR, strukturell unprofitabel

---

## 🎯 Was läuft GUT

- 🟢 **AMZN SELL +$23.45** — **TOP-WINNER**, hält seit gestern, weiter steigend
- 🟢 **NVDA SELL +$19.65** — TOP-WINNER, weiter stabil
- 🟢 **Unrealized +$43.39** — von +$25.77 in 60min **um +$17.62 gestiegen**!
- 🟢 **TSLA SELL +$2.85** — stark verbessert (war +$0.27)
- 🟢 **ETHUSD SELL gedreht** von -$0.22 auf +$0.68 ✅
- 🟢 **AMD BUY gedreht** von -$0.31 auf +$0.26 ✅
- 🟢 **3/3 neue SELL-Positionen vom Vorabend** (TSLA, ETHUSD, MSTR) — 2/3 sind in Plus
- 🟢 **API Health OK** — alle Endpoints responsive

---

## 🔴 Was läuft SCHLECHT

- 🔴 **1d PF 0.12** — Tag komplett rot, extrem verlustreich
- 🔴 **META BUY -$13.63 closed** — der "kritische Trade" hat zugeschlagen, größter 1d-Verlust
- 🔴 **MSTR BUY -$10.78 closed** — Whipsaw bestätigt, RE-ENTRY war Fehler
- 🔴 **BTCUSD BUY -$3.50** — Re-Entry BUY nach Close dreht auch ins Minus
- 🔴 **Asymmetrie 1d:** AvgWin $1.41 vs AvgLoss -$5.60 (4.0x!)
- 🔴 **Balance $894.38** — neuer lokaler Tiefpunkt, **-$14.36 in 60min**
- 🔴 **1309 trades, -$458** — Demo-Strategie klar unprofitabel
- 🔴 **All-Time PF von 0.85 auf 0.83** — strukturelle Verschlechterung
- 🔴 **Live-WR nur 50%** (3/6) — knapp über Münzwurf

---

## 🧠 Lessons

- 🔴 **META BUY ohne SL = -$13.63 Verlust** — bestätigt Vermutung aus #2814. Wenn Strategie kein SL hat, läuft sie unkontrolliert.
- 🔴 **MSTR Whipsaw-Pattern:** BUY → SELL → BUY → SELL (Closed) → BUY → Closed. 4 Direction-Flips in <2h = reine Zufallstreffer.
- 🟢 **Verbleibende Pos performen besser** — selektive Marktbewegung, aber Strategie trifft die "falschen" Pos (META/MSTR)
- 🔴 **META -$13.63 + MSTR -$10.78 = $24.41 Verlust in 60min** — beide Pos in der "Whipsaw-Gruppe" vom Vorabend
- 🟢 **Unrealized-Puffer +$43.39** reicht um Realisierungsverluste zu kompensieren
- 🟡 **BTCUSD BUY -$3.50** — möglicherweise nächster "kritischer Trade" wenn BTCUSD weiter fällt

---

## 📊 Standing

- 🚨 **Marvin 40+ Tage offline** → Standing Rule: KEIN Telegram-Notify
- ✅ **OBSERVE-MODE** bleibt
- ❌ **KEIN SSH** (Operator nicht verfügbar)
- 🚨 **Auto-Stop CONDITION**: 4/7 SSH-Trigger API-Truth → **NICHT erfüllt** (kein SSH-Trigger aktiv)
- 🟢 **API Health OK**, alle Datenpunkte updatebar

---

## 🎯 Action Items

- 🟢🟢 **AMZN +$23.45** — fast Best Trade (vs Best $27.38 ETHUSD 15.06), bald Take-Profit?
- 🟢 **NVDA +$19.65** — stabiler Winner
- 🟡 **BTCUSD -$3.50** — beobachten, könnte nächster SL-Trade werden
- 🟢 **Unrealized +$43.39 Puffer** — gesund
- 🟢 **OBSERVE-MODE** bleibt
- 🟢 **Nächste HB geplant** ~19:56 UTC (21:56 Berlin)
