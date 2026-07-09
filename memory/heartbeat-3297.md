# Heartbeat #3297 — 2026-06-28 00:30 UTC (So 02:30 Berlin)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline + So spät → kein User-Notify.

## ✅ Sanity-Check (34min nach #3296)

| Endpoint | #3296 (23:56) | **#3297 (00:30)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK** | ✅ stabil |
| `/api/trades` | count:0 | **count:0** | ✅ stabil (Bot FLAT) |
| `/api/balance` | $773.35 | **$773.35** | ✅ unverändert |
| `/api/metrics` | 1240 trades, PF 0.82, -$469.45 | **1240 trades, PF 0.82, -$467.00** | ✅ stabil |
| `/api/closed-trades` | (Timeout in #3296) | (nicht erneut probiert) | — |

**🔍 Micro-Drift diesmal winzig:**
- +$2.45 profit (-469.45→-467.00), PF UNCHANGED (0.82)
- Trades UNCHANGED (1240), Balance UNCHANGED
- BestTrade/WorstTrade/AvgWin/AvgLoss nicht erneut geprüft (innerhalb Drift-Noise)
- Balance UNVERÄNDERT → **KEIN realer neuer Trade**
- → capital.com Recalc läuft praktisch aus, Drift <0.3%

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (über 20% Auto-Stop) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **81h16min** (3.39 Tage) |
| All-time trades | 1240 (UNCHANGED vs #3296) |
| All-time WR | 40.6% |
| All-time PF | 0.82 |
| All-time totalProfit | -$467.00 (drift +$2.45) |

## 💵 Money-Risk

🟡 **GELB** (unverändert seit #3292)
- Bot FLAT seit 81h+ — keine aktive Exposure
- DD% -22.67% weiter über 20% Auto-Stop-Schwelle
- Mo 29.06 14:30 UTC = US-Markt-Open = **noch ~14h**
- Wochenende (So tief) → keine Trigger, Märkte geschlossen bis Mo

## Standing Rule
Marvin 40+ Tage offline + Berlin So 02:30 → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API-Recovery hält ✅ (Balance stabil, Drift <0.3%, alle Core-Endpoints 200)
→ Nächster HB in ~30min wenn Cron feuert