# HB #3446 — 2026-07-02 08:06 UTC (Berlin 10:06)

## Status: ✅ NORMAL — HEARTBEAT_OK

### Backend
- Health: UP, stable (15h+ uptime since recovery 01.07 16:00 UTC)
- API latencies: trades 1.4s, metrics 1.7s, balance 1.1s

### Portfolio
- Balance: **$10,758.17** (-$25.80 seit HB #3445)
- Open Positions: **8/8** (max reached)
- Floating PnL: **-$23.05** (Rauschen, Positionen erst 17min alt)

### Open Trades (alle eröffnet 07:49 UTC, alle BUY)
| Symbol | Size | Entry | Current | PnL |
|---|---|---|---|---|
| ETHUSD | 1.308 | 1616.37 | 1616.52 | -$0.82 |
| ETHUSD | 1.196 | 1615.52 | 1616.52 | +$0.14 |
| ETHUSD | 1.093 | 1615.83 | 1616.52 | -$0.17 |
| ETHUSD | 0.999 | 1614.53 | 1616.52 | +$0.98 |
| ETHUSD | 0.912 | 1613.96 | 1616.52 | +$1.35 |
| TSLA   | 26.500 | 423.35 | 423.36 | -$6.50 |
| BTCUSD | 0.060 | 60075.75 | 60182.25 | +$4.28 |
| AMZN   | 46.300 | 243.51 | 243.18 | -$22.31 |

**Beobachtung:** 5x ETHUSD als Split-Position-Ladder (5 Sub-Tranches, descending size 1.3→0.9).
Sieht nach normaler Grid-/Averaging-Strategie aus. KEIN sizing bug.

### Daily Metrics
- Daily PnL Closed: **+$606.01** (positiv ✅)
- Win Rate (today): 50.0% (an Grenze, aber ok)
- Profit Factor: 1.77 ✅
- Closed Count: 36 (API-bug zeigt evtl. weniger)

### Anomalien / Issues
- ❌ Sizing bug: NEIN
- ❌ AMZN TP anomaly: RESOLVED
- ❌ VIX Spike: NEIN
- ❌ Rate Limits: NEIN
- ⚠️ closed-trades API bug: PERSISTS (Lesson #24, bekannt)

### Decision
→ **HEARTBEAT_OK**, kein Trigger. Backend stable, Portfolio im Normalbereich, Daily PnL positiv.
5 unacked TGs bleiben unacked (kein Notify-Trigger).

### Next HB
~08:36 UTC (#3447)
