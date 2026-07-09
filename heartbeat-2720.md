# Heartbeat #2720 — 2026-06-14 18:26 UTC (Sonntag, 20:26 Berlin)

**Mission:** Trading Bot Monitoring · Marvin 38+ Tage offline → OBSERVE-MODE
**Status:** 🟡 GEMISCHT — Performance-Krise hält an, keine neuen Eskalationen

---

## 📊 Snapshot vs. HB #2719 (vor 60min)

| Metrik | HB #2719 (17:26) | HB #2720 (18:26) | Δ |
|---|---|---|---|
| Balance | $987.00 | **$987.41** | +$0.41 |
| Total Unrl | +$1.15 | **+$1.59** | +$0.44 |
| Open Pos | 2 | 2 | — |
| ETH BUY | -$3.34 (-1.25%) | **-$4.60 (-1.72%)** | -$1.26 |
| BTC SELL | +$4.49 (+1.39%) | **+$6.19 (+1.92%)** | +$1.70 |
| 1d PF | 0.08 (8T) | **0.11 (7T)** | +0.03 |
| 1d PnL | -$5.92 | -$4.14 | +$1.78 |
| Streak | 5 LOSS | 5 LOSS | — |

**ETH:** $1,663.77 → $1,659.21 (-$4.56) — Martingale leidet weiter, 8h 46min offen
**BTC:** $63,893.95 → $63,697.45 (-$196.50) — BTC SELL profitiert vom Fall

---

## 🟢 Positive Trends
1. **Total Unrl +$0.44** — BTC-SELL-Gewinn überkompensiert ETH-Verlust
2. **BTC SELL +$1.70** — größter offener Profit, +1.92% (Entry $64,438.75 vs $63,697.45)
3. **1d PF 0.11** — leicht besser (0.08 → 0.11), 1 Trade weniger (8→7 Closes)
4. **Live Win Rate 50%** — derzeit 1 Winner + 1 Loser unter offenen Pos
5. **Noch keine SSH-Trigger-Eskalation** — bleibt 1/5 (margin)
6. **Keine neuen Closes in 60min** — gleiche Daten wie HB #2719 (letzter Close 14.06. 10:12)

## 🟠 Kritisch / Beobachten
1. **Streak 5 LOSS unverändert** — kein neuer Close seit 8h+
2. **ETH BUY -$4.60** — ETH fällt stetig, Martingale-Schmerz
3. **MARGIN 51.29%** — weiter SSH-Threshold (Puffer -1.29pp)
4. **DEEP-18 Puffer 0.23pp** — Equity $988.18 vs $985 Schwelle
5. **1d PF 0.11** — TERRIBLE (5L/2W)
6. **7d PF 0.55** — vs All-Time 0.76, Recent-Performance sehr schwach
7. **Stale-Data Risiko** — 90+ min keine neuen Closes, Open-Pos-Daten sind 1h alt

## 🔴 Counter-Inkonsistenz (3. HB in Folge)
- **Overview** (realized): 2.267 Trades, -$1.619,71, WR 37.6%
- **Metrics** (All-time): 1.301 Trades, -$645,62, WR 39.8%
- **Diff:** +966 Trades, -$974,09 (Backend-Recalc-Theorie weiter aktiv)
- **All-time jumped:** 1.165 → 1.301 (+136 T), PnL -$479 → -$645 (-$166)
- **Open-Trade-PnL **fehlt** in `/api/metrics** (nur closed)

---

## 🎬 Action Items
- 🟢 **OBSERVE-MODE** — kein Auto-Stop, keine Telegram-Notify (Marvin offline)
- 🟢 **ESCALATION-Log** — Status quo (46. KS, 32. Critical, 17. Deep, 12. -18%, 2. -19%)
- 🟠 **ETH Martingale** — Entry $1.674,96 vs Current $1.659,21 → $-15,75 unter Entry
- 🟠 **BTC SELL im Profit** — bei BTC < $63.500 → +$10+ möglich
- 🟢 **Nächste HB geplant 19:26 UTC** — TREND bestätigen
- 🟢 **HWM Tracking** — von 1.208,48 (HB #2719) prüfen

## 📌 Lessons HB #2720
1. ETH BUY verschlechtert sich linear (ETH fällt), keine Reversal-Signale
2. BTC SELL verbessert sich (BTC fällt), größter offener Profit
3. 1d Performance-Krise hält an: PF 0.11, 28.6% WR
4. Counter-Inkonsistenz wächst (alle 3 Endpoints updaten, aber unterschiedlich)
5. OBSERVE-MODE funktioniert — keine Eskalation trotz Krise

---

*Auto-log: HB #2720 · 2026-06-14 18:26 UTC · Trading-Check · OBSERVE*
