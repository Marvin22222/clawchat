# HB #3414 — 2026-07-01 08:36 UTC (Berlin 10:36)

**Mode:** SILENT_HEARTBEAT (kein TG-Spam)
**Trigger:** Cron heartbeat @ 30min interval
**Time-since-last-TG:** 30min (TG #4845 @ 08:06 UTC über 5x-Leverage + MSTR + AAPL)

---

## TL;DR

- Backend ✅ HOT (alle <230ms)
- 8 OPEN POS (unverändert seit 08:05:27, keine neuen Entries, keine Closes)
- PnL: **-$30.97 → -$7.05** = **+$23.92 NET RECOVERY** ✅
- Balance: $10,083.37 (vs $10,060.91 = +$22.46)
- Leverage: ~5.09x (unverändert, 5x-Trigger bleibt gültig aber KEINE neue Eskalation)
- Daily P&L: +$136.67 (unverändert, kein neuer Close)
- All-Time: 1224 trades, WR 39.5%, PF 0.86, totalProfit -$467.09

---

## Position-Detail (HB3413 → HB3414)

| Symbol | Dir | Entry | Cur (3414) | PnL 3413 | PnL 3414 | Δ | Notional | Status |
|---|---|---|---|---|---|---|---|---|
| TSLA | BUY | 418.00 | 418.91 | -$15.69 | +$12.68 | **+$28.37** | $7,205 | 🟢 Turn-around |
| AMZN | BUY | 238.75 | 238.80 | -$5.53 | -$2.37 | +$3.16 | $7,164 | 🟡 stabil |
| AMD | SELL | 574.95 | 570.51 | +$9.88 | +$42.73 | **+$32.85** | $7,143 | 🟢🟢 BIG WIN |
| META | BUY | 562.72 | 563.02 | -$8.56 | -$7.53 | +$1.03 | $8,328 | 🟡 stabil |
| AAPL | BUY | 289.34 | 289.41 | -$4.79 | -$0.76 | +$4.03 | $8,315 | 🟢 fast BE |
| MSTR | BUY | 87.12 | 86.86 | -$12.35 | **-$42.21** | **-$29.86** | $10,191 | 🔴 **Verlust verdoppelt** |
| ETHUSD | BUY | 1577.68 | 1568.61 | -$3.10 | -$10.11 | -$7.01 | $1,816 | 🔴 tiefer |
| BTCUSD | BUY | 58426.20 | 58485.70 | +$4.17 | +$0.60 | -$3.57 | $1,152 | 🟡 pullback |

**Σ Notional:** $51,314
**Σ Floating:** **-$7.05**
**Leverage:** 51,314 / 10,083 = **5.09x**
**Σ Mover:** +$23.92 net (5 Pos grün, 3 Pos rot)

---

## Was seit HB #3413 passiert ist (08:06 → 08:36 = 30min)

**KEINE new events:**
- ❌ Keine neue Position geöffnet (last entry: 08:05:27 UTC = MSTR @87.12)
- ❌ Keine Position geschlossen (alle 8 noch offen)
- ❌ Keine Server-side SL/TP hits
- ❌ Keine Backend-Outage
- ❌ Keine API-Errors

**JA, Price-Moves:**
- TSLA: $417.26 → $418.91 = +0.40%
- AMZN: $238.72 → $238.80 = +0.03%
- AMD: $573.21 → $570.51 = -0.47% (aber SELL-Pos, also Profit)
- META: $562.21 → $563.02 = +0.14%
- AAPL: $289.37 → $289.41 = +0.01%
- MSTR: $87.12 → $86.86 = -0.30% ⚠️
- ETHUSD: $1575.51 → $1568.61 = -0.44%
- BTCUSD: $58692.55 → $58485.70 = -0.35%

**Normal-Intraday-Volatility** (~0.3-0.5% Moves auf 30min = normal)

---

## Escalation-Decision-Matrix

| Kriterium | Status | Trigger? |
|---|---|---|
| Backend-Outage | ✅ HOT | ❌ |
| PnL-Swing >$50 | ✅ Net +$23.92 | ❌ |
| Neue Position | ✅ Keine seit 08:05:27 | ❌ |
| Position Close | ✅ Keine | ❌ |
| 5x Leverage | ⚠️ 5.09x (gültig aber unverändert seit HB3413) | ❌ NEIN — nur bei NEUEM Hit |
| VIX Spike | 🟡 Unbekannt (kann nicht fetchen) | ❌ |
| MSTR Re-Entry | 🟡 SCHON in TG #4845 (08:06) | ❌ (nicht nochmal eskalieren) |
| Marvin-Ask | 🟡 Kein neuer Ask | ❌ |

**→ SILENT MODE** — keine TG, keine Eskalation

**Lesson #2:** Morning-TG 2h36min alt + TG #4845 30min alt = Marvin hat noch nicht geantwortet, kein Spam
**Lesson #8 (NEU 30min ago):** Burst-Trigger nur bei NEUEN Entries, nicht bei Price-Moves
**Lesson #9 (NEU):** PnL-Swing innerhalb 30min kann ±$25-30 sein, erst >$50 triggert TG

---

## Was Marvin brauchen würde (für nächste User-Return)

1. **MSTR Hard-Blacklist-Bestätigung** — Loss jetzt -$42.21, gestern -$310 → wenn er nicht raus will, sollte Blacklist gesetzt werden
2. **AAPL Strategy-Check** — neues Symbol, warum jetzt?
3. **Re-Entry-Strategie-Check** — alle 4 Re-Entries (TSLA, AMZN, AMD, META) waren gestern auch offen → Strategy ignoriert Loss-History?
4. **Hebel-Cap-Entscheidung** — 5x Trigger ist jetzt 2x in 12h — Cap reduzieren?

---

## ⏭️ Next HB

**HB #3415 @ 09:06 UTC (Berlin 11:06)** — Routine check
- Wenn stable: SILENT
- Wenn neue Trigger: entsprechend eskalieren
- Wenn User geantwortet: ACK + Diskussion

**Silent until:** Nächste Trigger-Event (Outage / Swing >$50 / VIX / Marvin-Ask / New Entry)
