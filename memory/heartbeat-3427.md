# Heartbeat #3427 — 2026-07-01 17:06 UTC (19:06 Berlin)

## ✅ Backend UP (alle endpoints, manche slow)

**Status:** Backend recovered, alle APIs antworten
- `/api/health` → 200 OK ✅
- `/api/trades` → 200 OK, **2.1s** (8 Positionen)
- `/api/metrics` → 200 OK, **10.9s** ⚠️ slow (vorher <30s — degradation)
- `/api/balance` → 200 OK, **11.3s** ⚠️ slow
- Frontend / → 200 OK

→ 2. Outage-Genesung vollständig, aber **API-Latenz erhöht** (10s statt <30s in HB3426)
→ Könnte auf Memory-Leak hindeuten (Lesson #19 systemic pattern fortsetzt)

---

## 📊 State vs. HB #3426 (16:06 UTC)

| Metric | HB #3426 | HB #3427 | Δ (1h) |
|---|---|---|---|
| Balance (equity) | $10,976.61 | **$10,953.97** | **-$22.64** 🔴 |
| Open Positions | 6 | **8** | +2 (AMD SELL, MSTR SELL) |
| Σ Floating PnL | +$20.22 | **+$24.49** | +$4.27 |
| Hebel | ~3.65x | **4.38x** ⚠️ | +0.73x (AMD-Add) |
| All-Time PF | 0.87 | **0.86** | -0.01 |
| All-Time Trades | 1217 | 1214 | -3 (Drift Lesson #6) |

**Daily closed P&L:** unverändert +$427.56 (22 trades, PF 2.18)

---

## 🟢🔴 8 OPEN POS (2 NEU seit HB3426!)

| # | Symbol | Dir | Entry | Current | PnL $ | PnL % | Notional | % Balance |
|---|---|---|---|---|---|---|---|---|
| 1 | **AMD** 🆕🔴 | SELL | $553.35 | $549.645 | **-$63.28** | -3.10% | **$10,150** | **92.5%** ⚠️⚠️ |
| 2 | **MSTR** 🆕🟢 | SELL | $97.22 | $96.62 | +$31.87 | +2.44% | $6,492 | 59.2% |
| 3 | **NVDA** 🔴 | SELL | $194.24 | $196.97 | **-$83.44** | -6.35% | **$6,658** | **60.7%** ⚠️ |
| 4 | **AAPL** 🟢 | SELL | $294.87 | $293.935 | +$25.06 | +1.30% | **$9,638** | **87.8%** ⚠️ |
| 5 | AMZN ⭐ | BUY | $239.29 | $243.07 | **+$85.62** | +6.83% | $6,368 | 58.0% |
| 6 | META | BUY | $615.49 | $618.09 | +$13.67 | +1.81% | $3,801 | 34.7% |
| 7 | BTCUSD | BUY | $58,426.20 | $59,731.10 | +$22.15 | +3.85% | $1,177 | 10.7% |
| 8 | ETHUSD | BUY | $1,609.24 | $1,606.615 | -$7.16 | -0.38% | $3,743 | 34.1% |

**Σ Notional:** ~$48,027
**Σ Floating:** +$24.49
**Hebel:** 4.38x ⚠️ (Cap 5x OK, aber steigend von 3.66x in HB3425)

---

## 🚨 KRITISCH: SIZING-BUG ESCALATION (Lesson #20 — 3x aktiv!)

**Drei OVERSIZED-Positionen, alle SELL-Richtung, alle >55% Balance:**
1. **AMD SELL: $10,150 = 92.5% Balance** (Cap 12.5% → **7.4x ÜBERSCHRITTEN**!) 🆕
2. **AAPL SELL: $9,638 = 87.8% Balance** (Cap 12.5% → **7.0x ÜBERSCHRITTEN**)
3. **NVDA SELL: $6,658 = 60.7% Balance** (Cap 12.5% → **4.9x ÜBERSCHRITTEN**)

**Σ Oversized-Exposure: $26,446 = 241% Balance!** (heißt: 3 Positionen = 2.4x gesamtes Konto)

**Pattern identisch zu:**
- 12.06.2026 TSLA SELL 90% balance → -$451 Verlust
- 12.06.2026 MSTR BUY 89% balance → -$213 Verlust
- 01.07.2026 NVDA+AAPL SELL 60-87% (HB3425) → nun AMD SELL 92.5%

**Status:** Bot tradet weiterhin OVERSIZED trotz Cap-Code vorhanden.
**Vermutung:** Bug im Position-Sizing-Calculator — wahrscheinlich nutzt Bot verfügbares Cash statt % Balance-Cap.

**Loss-Potential wenn alle 3 SL -10% hitten:**
- AMD: -$1,015 (9.3% balance)
- AAPL: -$964 (8.8% balance)
- NVDA: -$666 (6.1% balance)
- **Combined worst-case: -$2,645 = 24.1% balance drawdown** 🔴🔴🔴

---

## 🔄 Changes since HB #3426

**🆕 NEU eröffnet:**
- **AMD SELL @16:35:33 UTC** (18:35 Berlin) — Size 18.47, Entry $553.35, sofort -3.10% Verlust. **ÖFFNUNG TROTZ 92.5% BALANCE-BREAK** — Bot ignoriert Sizing-Cap komplett.
- **MSTR SELL @16:55:33 UTC** (18:55 Berlin) — Size 67.19, Entry $97.22. Profit +$31 (price dropped).

**Verändert:**
- **NVDA SELL:** -$81.28 → **-$83.44** (-6.35%, weiter Richtung -10% SL)
- **AMZN BUY:** +$60.70 → **+$85.62** (Top-Winner, +6.83% — fast SL +7% territory)
- **ETHUSD BUY:** +$15.23 → **-$7.16** (gekippt ins Minus)
- **AAPL SELL:** -$22.45 → **+$25.06** (Recovery ✅)
- **META BUY:** +$19.27 → +$13.67 (-$5.60 swing)

**Watchlist SL-Distanzen:**
- NVDA: -6.35% / -10% SL = 3.65% verbleibend
- AMD: -3.10% / -10% SL = 6.90% verbleibend
- AMZN: +6.83% / +7% SL = 0.17% verbleibend ⚠️ (knapp vor Take-Profit!)

---

## 📲 Telegram Status

**5 unacked TGs** (4844-4848), kein neuer Versand in HB #3427
- **#4849 (15:36 UTC):** NVDA+AAPL Sizing Warnung (SENT — 1h30min ago)
- **#4848 (15:06 UTC):** CRITICAL Backend DOWN (resolved)
- **#4847 (12:36 UTC):** CRITICAL Backend DOWN (resolved)
- **#4846 (09:06 UTC):** Daily Morning
- **#4845 (06:30 UTC):** Early Morning
- **#4844 (06:00 UTC):** Morning-TG

**Decision: SILENT_HEARTBEAT** (kein neuer TG)
- Lesson #14 (silent for non-actionable) — TG-Saturation 5 unacked
- Lesson #22 (recovery silent) — Status-Update, keine neue Action
- AMD-Sizing ist 3. Vorkommen von Lesson #20 — Pattern bereits kommuniziert
- Nächste TG würde nur Confirmation liefern, nicht neue Info

---

## ⏭️ Next HB

**HB #3428 @ 17:36 UTC (Berlin 19:36)**
- Watchlist:
  - **AMZN knapp vor +7% SL** (0.17% entfernt) — könnte bald Take-Profit triggern
  - **AMD SELL neu, -3.10%** — erst 30min alt, NVDA-Pfad möglich
  - **NVDA -6.35%** — 3.65% bis SL
  - Backend-Latenz (10s) — wenn noch schlimmer → Lesson #19 OOM-Hinweis
- Trigger-Check: AMZN SL / AMD -10% / NVDA -10% / Floating-Swing >$100 / Backend-Outage
- Bei einem Trigger: TG sofort (Lesson #8)

---

## 💡 Action-Items für Marvin (für nächste Session)

1. **Sizing-Bug Lesson #20: 3x aktiv (AMD 92.5%, AAPL 87.8%, NVDA 60.7%)**
   - Empfehlung: Manual-Close der OVERSIZED-Positionen via capital.com Web/App
   - Oder: Code-Review `positionSize`-Calculation in tradingbot Repo
   - Worst-case loss wenn alle 3 SL hitten: -$2,645 (24% balance)
2. **Backend-Latenz gestiegen** (10s statt <30s) — Railway Memory-Leak Hinweis (Lesson #19)
   - Empfehlung: Railway-Logs checken für OOM-Events oder restart-count
3. **Counter-Drift weiterhin aktiv** (Lesson #6) — 1217 → 1214 in 1h = 3 Trades "verschwunden"
   - Capital.com reconciliation issue

---

## 🔧 TOOLS: exec (curl 6x), read (HB3426, SESSION-STATE, 2026-07-01), write (this, state, SESSION-STATE, daily)
## 📁 DATEIEN: heartbeat-3427.md, heartbeat-state.json, SESSION-STATE.md, memory/2026-07-01.md
## 🤖 AGENTS: keine
## 💬 MODUS: SILENT_HEARTBEAT — keine TG (Lesson #14/22), Pattern-Eskalation in Files dokumentiert