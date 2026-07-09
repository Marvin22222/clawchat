# HB #3113 (19:56 UTC = 21:56 Berlin Mo 22.06)

## 📊 Snapshot vs #3112 (29min gap)
- **Balance:** $858.45 (vs $865.86 = **-$7.41** ⚠️)
- **Unrealized:** +$2.43 (vs +$11.18 — 6 Pos statt 8)
- **All-Time realized:** -$480.70 (vs -$459.38 = **-$21.32 schlechter** ⚠️)
- **Total trades:** 1288 (vs 1278, **+10 in 29min**)
- **24h-Closed:** -$12.08 (vs -$11.17, +2 neue: AMD-AAPL-Closes)

## API Status
- /health ✅ ok
- /balance ✅ $858.45
- /trades ✅ 6 Pos
- /closed-trades ✅ 374/30d (n=16 in 24h)
- /metrics ✅ WR 40.2%, PF 0.82, totalProfit -$480.70

## Open Positions (6, -2 vs #3112)
| Symbol | Dir | Entry | Now | PnL | % | Δ vs #3112 |
|--------|-----|-------|-----|-----|---|------------|
| NVDA | BUY | $209.95 | $208.19 | **-$4.14** | -3.79% | -$0.07 |
| BTCUSD | BUY | $64715.80 | $64407.95 | -$0.52 | -0.89% | +$0.29 ✅ |
| AMZN | BUY | $234.14 | $233.24 | **-$1.68** | -1.79% | -$0.96 |
| **META** | SELL | $572.46 | $563.88 | **+$8.84** | +6.49% | +$1.46 (Peak $10.84→$8.84) |
| ETHUSD | SELL | $1766.44 | $1732.37 | **+$3.57** | +3.29% | -$0.50 |
| **TSLA** | BUY | $406.62 | $404.81 | **-$3.64** | -2.03% | -$2.95 ⚠️ schnell |

→ **2 Positionen geschlossen**: AMD (-$2.90 realized), AAPL (+$1.99 realized)

## Closed seit #3112 (29min)
| Symbol | PnL | Δ vs unrealized |
|--------|-----|-----------------|
| AMD (19:55) | **-$2.90** ⚠️ | von +$1.28 unrealized → -$2.90 closed (**REVERSAL** -$4.18) |
| AAPL (19:31) | +$1.99 ✅ | von +$4.14 unrealized → +$1.99 closed (**EARLY EXIT** -$2.15) |

→ AMD Verlust-Reversal ist pain. AAPL hat +$2.15 Potential verschenkt für frühen Exit.

## 24h Closed (16 trades, -$12.08) ⚠️
Winners (7): TSLA +$17.09, AMZN +$10.96, AMD +$3.54, AAPL +$1.99, NVDA +$1.70, ETHUSD +$1.28, ETHUSD +$0.79, BTCUSD +$0.22
Losers (8): MSTR -$11.48, MSTR -$11.37, META -$8.83, AMZN -$8.29, MSTR -$4.10, AMD -$2.90, ETHUSD -$1.72, BTCUSD -$0.96

→ **MSTR dominiert weiterhin Losses** (3x closed heute, alle rot = -$26.95)

## Risk Assessment
- 🔴 **All-Time PnL -$21.32 in nur 29min** (schneller Bleed als üblich)
- 🔴 AMD-Reversal: +$1.28 unrealized → -$2.90 closed = -$4.18 verschwendet
- 🟡 AAPL Early-Exit: +$4.14 unrealized → +$1.99 closed = -$2.15 verschenkt
- 🟡 TSLA fällt schnell (-$3.64 in 28min, -2.03%), NVDA am SL-Rand (-3.79%)
- 🟢 META +$8.84 stabil, hat +6.49% erreicht (peak war $10.84)
- 🟢 ETHUSD +$3.57, BTCUSD -$0.52 (kaum bewegt)
- 🟢 Keine API-Errors, Bot läuft stabil
- 🟢 6 statt 8 Pos → weniger Exposure

## Marvin Status
- 40+ Tage offline (last 2026-04-30)
- Berlin 21:56 Mo Abend → definitiv Feierabend/Netflix
- **OBSERVE-MODE hält**: kein Crash/Spike, nur normaler Bleed
- Strukturelle Unprofitabilität (PF 0.82, WR 40.2%) bleibt bestehen
- **KEIN Notify** — Marvin reagiert eh nicht, Demo-Bot, kein Echtgeld
- Beobachte weiter: 2 von 6 Pos nahe SL (TSLA, NVDA)

## Decision
- **HEARTBEAT_OK** ✅
- KEIN Telegram-Notify
- Session-Doku für nächsten Sync
- Strukturelle Probleme (Früh-Exits, Reversals) bleiben ungelöst — Aufgabe für wenn Marvin zurück
- Nächster HB in ~30min (#3114)