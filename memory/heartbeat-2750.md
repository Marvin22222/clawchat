# Heartbeat #2750 — 2026-06-15 15:56 UTC (17:56 Berlin Mo)

## 🟢🟢 MASSIVE RECOVERY: Equity $1,017.04 (Puffer $17), Margin 43.67% CLEARED, MSTR SELL closed -$10.71, 4 Pos +$18.05 unrealized, NVDA +$7.03 leading

### Live Status (API-Truth via /api/overview + /api/risk/summary + /api/trades)
- **Balance:** **$998.72** (vs $995.74 #2749, **+$2.98 marginal recovery**, **noch $1.28 UNTER $1000**) 🟡
- **Equity:** **$1,017.04** (vs $1,000.05 #2749, **+$16.99 RECOVERY**, **Puffer $17.04 ÜBER $1000!**) 🟢
- **Available:** $562.70
- **Used:** $436.18 (vs $516.02 #2749, **-$79.84 durch MSTR Close!**)
- **Free Margin:** 56.33% (vs 48.18% #2749, **+8.15pp**)
- **Margin Util:** **43.67%** (vs 51.82% #2749, **-8.15pp CLEARED von 50% Threshold!**) 🟢🟢
- **HWM (/api/risk/summary):** **$1,275.61** (vs $1,190.52 /api/overview, **$85.09 HÖHER**)
  - HWM-Methodology-Switch zwischen Endpoints bleibt!
  - Equity $1,017.04 vs HWM $1,275.61 → DD% = -$258.57 / -20.27%
- **DD%:** **-20.27%** (vs -20.51% #2748 /api/risk/summary, **leicht BESSER**) 
  - DEEP-18/19/20 alle IN (Puffer -0.27pp auf DEEP-20)
  - DEEP-21 OUT (Puffer +0.73pp)
- **30d Sharpe/Sortino/Calmar:** (nicht von /api/overview abrufbar diese Runde)
- **7d PF:** 0.64 (vs 0.67 #2749, -0.03 durch MSTR close)

### ⚠️ SSH-Trigger (MIT /api/risk/summary HWM $1,275.61)
1. **Margin 50%** → 🟢 **CLEARED** (43.67%, Puffer **+6.33pp**)
2. **Equity $985** → 🟢 CLEARED (Puffer +$32.04)
3. **DD% -18% (DEEP-18)** → 🔴 FIRED (-20.27%, Puffer -2.27pp)
4. **DD% -19% (DEEP-19)** → 🔴 FIRED (Puffer -1.27pp)
5. **DD% -20% (DEEP-20)** → 🔴 FIRED (Puffer -0.27pp, **KNAPP!**)
6. **DD% -21% (DEEP-21)** → 🟢 CLEARED (Puffer +0.73pp)
7. **$980 Puffer** → 🟢 CLEARED (Puffer +$37.04)

**SSH-Trigger Status:** Equity & Margin BEIDE cleared! DD% DEEP-18/19/20 escalation only.
**SSH würde nicht feuern** (Haupttrigger: Equity + Margin = OK). DEEP-Levels sind Beobachtungs-Marker.

### Open Positions (4 — MSTR SELL closed!)
| Symbol | Dir | Entry | Current | PnL | % | Size | Δ seit #2749 |
|--------|-----|-------|---------|-----|---|------|--------------|
| TSLA | BUY | 410.43 | 410.11 | **-$0.53** | -0.43% | 1.5 | +$0.67 BESSER (war -$1.20) 🟡 |
| NVDA | BUY | 209.43 | 212.295 | **+$7.03** | +5.79% | 2.9 | +$2.58 BESSER! 🟢🟢 |
| BTCUSD | BUY | 65606.65 | 67145.6 | **+$6.66** | +3.98% | 0.0051 | +$2.20 BESSER! 🟢🟢 |
| AMZN | BUY | 242.99 | 246.465 | **+$5.28** | +6.04% | 1.8 | +$0.49 BESSER! 🟢 |
| | | | | **+$18.44** | | | **+$13.90 BESSER!** 🟢🟢 |

**Total Notional:** ~$1,634 (vs $1,646 #2749)
**Win Rate Live: 75% (3W/1L)**

### 🚨 Kritische Ereignisse seit #2749 (30min)
1. **🟢🟢 MSTR SELL closed -$10.71 @ 15:44:15** (war -$8.33 letzte HB, **-$2.38 DEEPER als letzter Stand**) — Bot cut loss! Realisierter Verlust, NICHT mehr im offenen Portfolio
2. **🟢🟢 TSLA RE-ENTRY erholt sich** -$1.20 → -$0.53, TSLA stieg leicht von $409.595 → $410.11
3. **🟢🟢 NVDA +$2.58 BESSER** — $211.265 → $212.295 = +5.79% ÜBER Entry! **Stärkster Open-Trade-Gewinner**
4. **🟢🟢 BTCUSD +$2.20 BESSER** — BTC $66,645.7 → $67,145.6 = +3.98% ÜBER Entry, BTC stark!
5. **🟢 AMZN +$0.49 BESSER** — $246.14 → $246.465 = +6.04% ÜBER Entry
6. **🟢🟢 Margin BREACH CLEARED** — 51.82% → 43.67% (Used: $516.02 → $436.18 = -$79.84 durch MSTR close)

### 📊 7d/30d/All-Time Metriken
| Period | WR | PF | PnL | Trades | vs #2749 |
|--------|-----|-----|-----|--------|----------|
| **1d (10t)** | 30.0% | 0.85 | **-$4.89** | 10 (3W/7L) | vs 9t +$5.82 PF 1.25 #2749, **MSTR close -$10.71 kippte 1d in VERLUST!** 🔴 |
| 7d | 30.8% | 0.64 | -$89.90 | 91 | WR 31.9→30.8, PF 0.67→0.64 (MSTR impact) |
| 30d | 37.1% | 0.75 | -$243.69 | 407 | WR 37.6→37.1, PF 0.78→0.75 (vs #2749 410t) |
| All | 40.0% | 0.79 | -$517.03 | 1,136 | WR 39.8→40.0, **Trade count 1281→1136 = DB-RECALC!** |

**All-Time Realized (cumulative):** -$1,601.70 (from 2,166 trades)
**AvgWin $4.16 vs AvgLoss -$3.55** (asymmetrisch positiv)
**Best Trade ever: $27.38 (ETHUSD heute 12:48:12)** 🟢🟢🟢
**Worst Trade: -$19.60** (vs -$14.57 7d-window)

### 1d Trade Log (last 10 closes)
| Time | Symbol | PnL |
|------|--------|-----|
| 15:44 | MSTR | **-$10.71** 🔴🔴 (MSTR SELL close) |
| 15:05 | TSLA | -$8.30 🔴🔴 (TSLA old close vor RE-ENTRY) |
| 13:55 | MSTR | +$1.05 🟢 |
| 13:39 | TSLA | -$2.29 🔴 |
| 13:31 | AMD | -$2.26 🔴 |
| 13:30 | META | -$5.51 🔴 |
| 12:48 | **ETHUSD** | **+$27.38** 🟢🟢🟢 (BEST TRADE EVER) |
| 12:19 | AMD | +$0.29 🟢 |
| ... | ... | ... |

### 🔥 Streak
- **Current Streak: 1 WIN** (NVDA +$7.03 läuft, gilt als open WIN)
- Day PnL noch im Minus (-$4.89), aber alle 3 BUY-Positionen grün

### ⚠️ SSH-Consider Status
- **0/2 SSH-Haupttrigger FIRED (Margin cleared, Equity cleared)**
- **3/5 DEEP-Trigger FIRED (-18/-19/-20%)** — Tracking-Marker, kein SSH-Auslöser
- **DEEP-20 ist nur 0.27pp ÜBER Threshold!** Bei nächstem 1% Verlust → DEEP-21 IN
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline) → **OBSERVE & LOG**
- **Standing Rule:** KEIN Telegram-Notify

### 🚨 Lessons (HB #2750) — GROSSE ERHOLUNG

1. 🟢🟢🟢 **MARGIN CLEARED 51.82% → 43.67%** — MSTR Close hat Used-Margin $79.84 reduziert! SSH-Trigger 1 nicht mehr aktiv!
2. 🟢🟢 **EQUITY +$16.99 RECOVERY** — $1,000.05 → $1,017.04, komfortabler $17-Puffer
3. 🟢🟢 **UNREALIZED +$13.90 BESSER** — +$4.54 → +$18.44, NVDA + BTCUSD führen den Rebound
4. 🟡 **MSTR SELL closed -$10.71** — $2.38 schlimmer als letzter Stand -$8.33, ABER durch andere Wins kompensiert
5. 🟡 **1d von +$5.82 #2749 → -$4.89** — MSTR Close kippte Tag ins Minus
6. 🟢 **NVDA +5.79% ÜBER Entry** — stärkster Open-Trade
7. 🟢 **BTCUSD +3.98% ÜBER Entry** — BTC bei $67,145 (vs $66,400 #2749)
8. 🟢 **AMZN +6.04% ÜBER Entry** — halten stabil
9. 🟡 **TSLA RE-ENTRY -$0.53** — erholt sich von -$1.20, noch minimal Verlust
10. 🟡 **All-time Trade count 1281→1136 = DB-RECALC** — Bestand reduziert um 145 Trades! Datenbank-Recalculation oder Reset?
11. 🟠 **DEEP-20 nur 0.27pp ÜBER Threshold** — sehr knapp! Bei Equity-Drop um 1% → DEEP-21 IN
12. 🟠 **HWM-Methodology-Switch** — /api/overview HWM $1,190.52 vs /api/risk/summary $1,275.61. Equity $1,017.04 → DD% zwischen -14.6% (overview) und -20.27% (risk/summary)!
13. 🟠 **OBSERVE-MODE** — SSH nicht möglich (Marvin 38+ Tage offline)
14. 🟢 **Worst Trade all-time: -$19.60** — Bestätigt dass MSTR close -$10.71 NICHT der Worst war, also "normaler" Loss

### 📌 Action Items

1. 🟢 **Recovery läuft!** Equity über $1000 mit $17 Puffer, Margin cleared
2. 🟡 **Balance noch $1.28 UNTER $1000** — bei nächster 1d Win → wieder drüber
3. 🟡 **DEEP-20 0.27pp über Threshold** — kritischer Marker, beobachten
4. 🟠 **HWM-Methodology-Inkonsistenz weiter aktiv** — für SSH-Entscheidungen wichtig
5. 🟢 **4 Positionen +$18.44 unrealized** — gute Recovery-Basis
6. 🟢 **Nächste HB geplant ~16:26 UTC (18:26 Berlin Mo)** — TREND bestätigen
