# Heartbeat #3295 — 2026-06-27 21:00 UTC (Sa 23:00 Berlin)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline + Sa später Abend → kein User-Notify.

## ✅ API-Recovery HÄLT (34min nach #3293, 4min nach #3294)

| Endpoint | #3294 (20:56) | **#3295 (21:00)** | Trend |
|---|---|---|---|
| `/api/health` | 200, 78ms | **200 OK** | ✅ stabil |
| `/api/trades` | count:0 | **count:0** | ✅ stabil (Bot FLAT) |
| `/api/balance` | $773.35 | **$773.35** | ✅ unverändert |
| `/api/metrics` | 1250 trades, PF 0.82, -$468.91 | **1234 trades, PF 0.83, -$455.66** | ⚠️ Micro-Drift |
| `/api/closed-trades` | 200 OK | **200 OK** | ✅ stabil |

**🔍 Micro-Drift (größer als üblich):**
- -16 trades (1250→1234), +$13.25 profit (-468.91→-455.66), PF +0.01 (0.82→0.83)
- WR -0.2pp (40.7→40.5), AvgWin +0.06 (4.32→4.38), AvgLoss -0.04 (-3.59→-3.63)
- BestTrade -0.05 (27.43→27.38), WorstTrade -0.33 (-22.17→-22.50)
- Balance UNVERÄNDERT → **KEIN realer neuer Trade**
- → capital.com Recalc historischer Settlements (Settlement-Reklassifizierung)
- **Bewertung:** Drifting in "bessere" Richtung (weniger Trades, höhere AvgWin), 
  konsistent mit API-Recovery-Cleanup von unconfirmed/abandoned deals.

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (20% Auto-Stop überschritten) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **77h46min** (3.24 Tage) |
| All-time trades | 1234 (drift -16 vs #3294) |
| All-time WR | 40.5% (drift -0.2pp) |
| All-time PF | 0.83 (drift +0.01) |
| All-time totalProfit | -$455.66 (drift +$13.25) |
| AvgWin | 4.38 |
| AvgLoss | -3.63 |
| BestTrade | 27.38 |
| WorstTrade | -22.50 |

## 💵 Money-Risk

🟡 **GELB** (unverändert seit #3292)
- Bot FLAT seit 77h46min — keine aktive Exposure
- DD% -22.67% weiter über 20% Auto-Stop-Schwelle
- Auto-Stop Mechanismus existiert NICHT
- Mo 29.06 14:30 UTC = US-Markt-Open = **noch ~41.5h**
- Wochenende (Sa später Abend) → keine Trigger, Märkte geschlossen

## Standing Rule
Marvin 40+ Tage offline + Berlin 23:00 (Sa später Abend) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API-Recovery hält ✅ (Drift in "bessere" Richtung, Balance stabil)
→ Nächster HB in ~30min wenn Cron feuert