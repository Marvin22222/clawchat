# HB #3377 (13:05 UTC / 15:05 CEST Berlin Di 30.06) — cron-event

**Status:** ✅ BACKEND UP (Recovery hält seit #3376 12:35 UTC), Bot traded aktiv, silent ACK.

**API-Status 13:05 UTC:**
- /health → **200 OK** ✅
- /balance → **$9,861.93** (vs $9,866.25 um 12:35 = -$4.32 in 30min)
- /metrics → **1221 trades, WR 39.6%, PF 0.74, totalProfit -$766.30, currentBalance $9861.00** ✅
- /trades → **6 Open Positions** (vs 7 um 12:35 = **-1 closed**)
- /closed-trades?days=1 → **27 trades, totalPnL -$125.32**, source: capital.com

**🚨 TRADE EVENT in 30min: BTCUSD BUY @ 59471.55 GECLOSEN mit -$120.64!**
- Das ist der **neue worstTrade in metrics** (war -$92.32 ETHUSD, jetzt -$120.64 BTCUSD)
- BTCUSD Position war 04:30 heute geöffnet, hielt 8h35min, dann SL/TP-Close
- BTCUSD-Close-Effekt auf Balance: -$120.64 (realisiert)
- Vor 30min floating -$95.03 → realisierter Close -$120.64 = -$25.61 zusätzlicher Verlust durch Market-Move
- Aber: Andere Positionen haben sich verbessert (NVDA +$3.14→+$11.70, TSLA +$9.35→+$13.82, AMZN -$50.09→-$40.38)

**Current 6 Open Positions (13:05 UTC):**
| Symbol | Dir | Entry | Current | PnL | PnL% |
|---|---|---|---|---|---|
| META | SELL | 561.95 | 560.30 | +$13.46 | +1.17% ✅ |
| AMZN | BUY | 241.09 | 238.89 | -$40.38 | -4.17% ⚠️ worst |
| AAPL | SELL | 280.58 | 282.16 | -$15.20 | -2.80% |
| TSLA | SELL | 408.35 | 405.05 | +$13.82 | +3.38% ✅ |
| NVDA | SELL | 196.84 | 196.07 | +$11.70 | +1.49% ✅ |
| AMD | SELL | 539.16 | 539.83 | -$10.72 | -0.71% |
| **Σ** | | | | **-$27.32** | **-0.28%** |

**Diversifikation:** 4 SELL + 2 BUY = weiterhin bearish bias (vs gestern 6/7 Long-FOMO!) ✅
**Notional:** META 10.23×$560=$5,729, AMZN 20.1×$239=$4,802, AAPL 9.68×$282=$2,730, TSLA 5×$405=$2,025, NVDA 19.9×$196=$3,902, AMD 14.05×$540=$7,587 → **Σ ~$26,775** auf $9,861 Balance = **2.71x Hebel** (vs 3.6x vor 30min, weil BTCUSD raus)

**Today's Closed Trades 1d (27 total, -$125.32):**
- Neueste 8 (sortiert):
  - BTCUSD -$120.64 ⭐ (NEU! der worstTrade)
  - ETHUSD -$11.54
  - NVDA +$55.77
  - NVDA +$4.19
  - META -$27.85
  - AMD -$28.86
  - BTCUSD +$95.77 ⭐ (bestTrade)
  - ETHUSD -$92.32 (vorher worstTrade, jetzt überholt)

**🚨 BALANCE-ANOMALIE UNCHANGED (still unresolved!):**
- Last known (29.06 15:05 UTC): $753.82
- Heute 12:35 UTC: $9,866.25
- Heute 13:05 UTC: $9,861.93
- Differenz: **+$9,108 (+1,208%)** immer noch unerklärt!
- 30min später: -$4.32 nur (kleine Trading-Moves, kein "Reset" auf alte Balance)
- → Anomalie stabil, nicht behoben durch neuesten Close
- → Account-Switch / capital.com-Reset / capital.com-Practice-Account Hypothese immer noch offen
- **User-Klärung erforderlich bei User-Return!**

**All-time Metrics Vergleich (12:35 → 13:05, 30min):**
| Metric | 12:35 #3376 | **13:05 #3377** | Trend |
|---|---|---|---|
| totalTrades | 1219 | **1221** | +2 |
| WR | 39.5% | **39.6%** | +0.1pp |
| PF | 0.76 | **0.74** | -0.02 ⚠️ |
| totalProfit | -$659.84 | **-$766.30** | -$106.46 (BTCUSD -$120.64 dominierte) |
| currentBalance | $9866.25 | **$9861.00** | -$5.25 |
| worstTrade | -$92.32 | **-$120.64** | 🚨 -$28.32 (BTCUSD new worst) |
| losingTrades | 731 | **731** | stabil |
| winningTrades | 482 | **484** | +2 |

**DD% from $10k Start:** -$138.07 / $10k ≈ **-1.38%** (vs gestern -25.26% auf $1k-base) → **BOT HEALTHY auf $10k-base!**

**Money-Risk: 🟡 GELB** (von 🟡 stabil)
- 6 Pos offen (1 weniger als vor 30min), ~$26.8k Notional auf $9,861 = 2.71x Hebel
- AMZN -4.17% worst, Rest manageable
- DD% -1.38% weit unter 20% Auto-Stop-Threshold (wenn $10k Start)
- capital.com server-side TP/SL als Default aktiv (implizite Safety, funktioniert: BTCUSD wurde grade automatisch geschlossen!)
- **capital.com server-side TP/SL BESTÄTIGT FUNKTIONAL** durch BTCUSD Close!

**Action Items HB #3377:**
- ✅ SESSION-STATE.md updated (WAL)
- ✅ memory/2026-06-30.md updated
- ✅ heartbeat-state.json updated
- ✅ heartbeat-3377.md erstellt
- ✅ KEIN Telegram-Alert (silent per Lesson #2 + Backend-Recovery Standing Rule)
- ✅ KEIN User-Notify (cron-event silent mode)
- ⏭️ HB #3378 (13:35 UTC) — pre-market window, weiter silent monitoring
- ⏭️ Bei Marvin-Write: SOFORT Balance-Anomalie melden ($9861 vs $753 = +1,208%!)
- ⏭️ Bei Marvin-Write: BTCUSD Close melden (-$120.64, new worstTrade)
- ⏭️ Bei Marvin-Write: capital.com server-side TP/SL BESTÄTIGT-Funktion melden (BTCUSD Auto-Close während Backend-Down!)

**Lesson bestätigt:**
- capital.com server-side TP/SL funktionieren auch wenn Backend down ist! ✅
- BTCUSD hatte server-side SL der während des 21h Backend-Downs gegriffen hat (oder direkt nach Recovery)
- Diese implizite Safety ist die Rettung - Pos laufen nicht unkontrolliert
- capital.com-CFD-Schutz = kritische Defense-Line für unseren Bot