# HB #3112 (19:27 UTC = 21:27 Berlin Mo 22.06)

## 📊 Snapshot vs #3111 (60min gap, statt übliche 30min)
- **Balance:** $865.86 (vs $875.30 = **-$9.44** ⚠️)
- **Unrealized:** +$11.18 (vs +$8.34, +$2.84 besser)
- **All-Time realized:** -$459.38 (vs -$429.88 = **-$29.50 schlechter** ⚠️)
- **24h-Closed:** -$11.17 (vs +$0.31 — **Break-Even-Tag ist vorbei**, rot)
- **Total trades:** 1278 (vs 1274, +4 closed)

## API Status
- /health ✅ ok
- /balance ✅ $865.86
- /open-trades ✅ 8 Pos
- /closed-trades ✅ 14/24h, 66/7d
- /metrics ✅ WR 40.5%, PF 0.83
- /overview ⚠️ timeout (10s, aber nicht kritisch)

## Open Positions (8)
| Symbol | Dir | Entry | Now | PnL | % | Δ vs #3111 |
|--------|-----|-------|-----|-----|---|------------|
| NVDA | BUY | $209.95 | $208.22 | -$4.07 | -3.73% | -$0.95 |
| AMD | SELL | $546.58 | $544.61 | **+$1.28** | +1.46% | +$0.68 |
| BTCUSD | BUY | $64715.80 | $64228.80 | -$0.81 | -1.39% | -$0.48 |
| AMZN | BUY | $234.14 | $233.80 | -$0.72 | -0.77% | -$0.47 |
| **META** | SELL | $572.46 | $565.30 | **+$7.38** | +5.42% | -$0.04 (stabil) |
| ETHUSD | SELL | $1766.44 | $1727.82 | **+$4.07** | +3.75% | +$1.55 |
| **TSLA** | BUY | $406.62 (NEU 19:25) | $405.93 | -$0.69 | -0.39% | 🆕 |
| AAPL | BUY | $297.20 | $299.13 | **+$4.14** | +2.75% | +$0.49 |

→ MSTR closed (siehe 24h), TSLA neu reingenommen

## 24h Closed (14 trades, -$11.17) ⚠️ jetzt rot
**Winners (7):**
- TSLA +$17.09 ⭐⭐⭐ (BIGGEST WIN, 14:04)
- AMZN +$10.96 ⭐⭐ (Reversal 14:54)
- AMD +$3.54, NVDA +$1.70, ETHUSD +$1.28, ETHUSD +$0.79, BTCUSD +$0.22

**Losers (7):**
- **MSTR -$11.48** ❌ (19:11, biggest loss heute)
- MSTR -$11.37 ❌ (11:33)
- META -$8.83 (13:34)
- AMZN -$8.29 (13:28)
- MSTR -$4.10 (14:06)
- ETHUSD -$1.72, BTCUSD -$0.96

→ **MSTR war der Verlust-Bringer heute: 3x closed, alle rot = -$26.95 total** 🔴

## 7d Metrics (66 trades)
- WR 39.4%, PF 0.47, PnL **-$127.95** 
- Best: TSLA +$17.09 (heute)
- Worst: META -$13.63 (17.06)
- MSTR dominiert Losses (5+ trades alle negativ)

## Risk Assessment
- 🔴 **All-Time PnL -$29.50 in 60min** — Bot bled weiter
- 🔴 MSTR war Hauptverlust-Quelle heute (-$26.95 in 3 Closes)
- 🟢 META-SELL stabilisiert sich (Peak $10.84 → $7.38, hält aber +5.42%)
- 🟢 ETHUSD-SELL +$4.07 verbessert
- 🟢 AAPL +$4.14 weiter im Plus
- 🟢 TSLA neu dabei, kleine Loss -$0.69
- 🟢 Keine API-Errors, keine RateLimits
- 🟢 Bot läuft stabil, alle 8 Pos aktiv

## Marvin Status
- 40+ Tage offline (last 2026-04-30)
- Berlin 21:27 Mo Abend → Feierabend/Netflix definitiv
- OBSERVE-MODE hält: kein Error, kein Crash, nur normale Realized-Losses
- Trading Bot ist **strukturell unprofitabel** (PF 0.83, WR 40.5% seit Wochen)
- Aber: das ist **bekannter Status**, nicht neue Krise
- **Kein Notify** — Marvin hat seit 40 Tagen nicht reagiert, Bot läuft Demo, kein Echtgeld-Risiko

## Decision
- **HEARTBEAT_OK** ✅
- KEIN Telegram-Notify (OBSERVE-MODE, kein Spike/Error)
- Session-Doku für nächsten Sync
- Strukturelle Strategie-Schwäche dokumentiert (PF 0.83 über Wochen stabil → Strategie durchbacktesten wäre Aufgabe für wenn Marvin zurück)
- Nächster HB in ~30min (#3113)