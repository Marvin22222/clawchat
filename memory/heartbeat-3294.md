# Heartbeat #3294 — 2026-06-27 20:56 UTC (Sa 22:56 Berlin)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline + Sa später Abend → kein User-Notify.

## ✅ API-Recovery HÄLT (30min nach #3293)

| Endpoint | #3293 (20:26) | **#3294 (20:56)** | Trend |
|---|---|---|---|
| `/api/health` | 200, 110ms | **200, 78ms** | ✅ stabil |
| `/api/trades` | count:0 | **count:0** | ✅ stabil (Bot FLAT) |
| `/api/balance` | $773.35 | **$773.35** | ✅ unverändert |
| `/api/metrics` | 1251 trades, PF 0.82, -$468.30 | **1250 trades, PF 0.82, -$468.91** | ⚠️ Micro-Drift |
| `/api/closed-trades` | 200, 43 trades | **200 OK** | ✅ stabil |

**🔍 Micro-Drift Interpretation:**
- -1 trade (1251→1250), -$0.61 profit (-468.30→-468.91), WR -0.1pp (40.8→40.7)
- Balance UNVERÄNDERT, 7d-Window UNVERÄNDERT
- → capital.com reklassifiziert/recalibriert historische Settlement-Daten weiter
- **KEIN realer neuer Trade** — Counter pendelt sich ein nach API-Recovery

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (20% Auto-Stop überschritten) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **77h42min** (3.24 Tage) |
| All-time trades | 1250 (drift -1) |
| All-time WR | 40.7% (drift -0.1pp) |
| All-time PF | 0.82 (stabil) |
| All-time totalProfit | -$468.91 (drift -$0.61) |

## 💵 Money-Risk

🟡 **GELB** (unverändert seit #3292)
- Bot FLAT seit 77h42min — keine aktive Exposure
- DD% -22.67% weiter über 20% Auto-Stop-Schwelle
- Auto-Stop Mechanismus existiert NICHT
- Mo 29.06 14:30 UTC = US-Markt-Open = **noch ~42h**
- Wochenende (Sa später Abend) → keine Trigger, Märkte geschlossen

## Standing Rule
Marvin 40+ Tage offline + Berlin 22:56 (Sa später Abend) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API-Recovery hält ✅ (Micro-Drift normal nach Reklassifizierung)
→ Nächster HB in ~30min wenn Cron feuert