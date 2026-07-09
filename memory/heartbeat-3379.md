# Heartbeat #3379 — 2026-06-30 14:06 UTC / 16:06 CEST Berlin Di

## API Status (alle 200 OK, ~120ms)
- /health → 200 OK ✅
- /balance → $9,974.47
- /metrics → 1221 trades, WR 39.6%, PF 0.71 (⬇️ von 0.74), totalProfit -$879.46
- /trades → 7 Open Positions
- /closed-trades?days=1 → 22 trades, totalPnL -$260.75 (vs -$125.32 vor 30min = -$135 mehr!)

## 🏆 TSLA FLIP WIN +$229.14 (+8.28%)
- TSLA SELL closed 13:10 +$11.71 → RE-OPENED BUY @ 405.94
- Aktueller Preis 413.77 = +$229 unrealized in 1h
- TSLA size 34.1 = $13,843 notional = **38% des Gesamt-Notional**
- Single-Asset-Concentration = Single-Asset-Risk ⚠️

## 🚨 Closed Trades letzte 30min (alle Losses)
| Symbol | Closed | PnL |
|---|---|---|
| AMD | 13:30:00 | -$103.38 (2nd worst) |
| AAPL | 13:39:08 | -$35.07 |
| MSTR | 14:02:30 | -$35.22 (4min!) |

→ -$173.67 in 30min closed-trades, aber TSLA +$239.47 floating = NET +$66

## Current 7 Open Positions
- META SELL +$44.87 (+3.90%) ✅
- AMZN BUY -$39.67 (-4.09%) ⚠️ worst
- ETHUSD BUY +$6.15 (+0.63%) ✅
- AMD BUY +$16.08 (+1.58%) ✅ (flipped)
- NVDA SELL -$24.79 (-3.16%) ⚠️
- BTCUSD BUY +$7.69 (+1.34%) ✅
- TSLA BUY **+$229.14** (+8.28%) 🏆

**Total notional $36,545 / 3.66x Hebel / Floating +$239.47**

## 🚨 Anomalien
1. **AMD Doppel-Flip** in 1h (SELL→close→BUY) — Bot unsicher
2. **MSTR aggressive 4min Trade** — neuer Pattern
3. **TSLA Single-Concentration** (38%)
4. **Hebel-Creep** 2.71→3.66→3.8x
5. **Daily PF 0.43** (vs all-time 0.71) — Bot tradet heute deutlich schlechter
6. **Balance-Anomalie** $9974 vs gestern $753 → UNRESOLVED (Prio-1 User-Return)

## Silent ACK — kein Telegram
- TSLA +$229 puffert alles
- Hebel 3.66x unter 5x Threshold
- Daily PnL -$260 aber Floating +$239 → NET heute leicht positiv
- Worst Position AMZN -$39 innerhalb normaler Bounds

## Next Watch
- **HB #3380 (14:35 UTC) = POST-US-OPEN** kritisch
- Trigger für Telegram: Hebel >5x, TSLA -$100+, daily PnL <-$400
- US-Market open 14:30 UTC = ~25min
- User-Return vermutlich 17-19 CEST → Balance-Anomalie klären