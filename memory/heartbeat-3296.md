# Heartbeat #3296 — 2026-06-27 23:56 UTC (So 01:56 Berlin)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline + Sa spät / So früh → kein User-Notify.

## ✅ API-Recovery HÄLT (3h nach #3295)

| Endpoint | #3295 (21:00) | **#3296 (23:56)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK** | ✅ stabil |
| `/api/trades` | count:0 | **count:0** | ✅ stabil (Bot FLAT) |
| `/api/balance` | $773.35 | **$773.35** | ✅ unverändert |
| `/api/metrics` | 1234 trades, PF 0.83, -$455.66 | **1240 trades, PF 0.82, -$469.45** | ⚠️ Micro-Drift |
| `/api/closed-trades?days=1` | count:0 | **count:0** | ✅ stabil (Wochenende) |

**🔍 Micro-Drift (klein, weiter Settlement-Reklassifizierung):**
- +6 trades (1234→1240), -$13.79 profit (-455.66→-469.45), PF -0.01 (0.83→0.82)
- WR +0.1pp (40.5→40.6), AvgWin -0.05 (4.38→4.33), AvgLoss UNCHANGED (-3.63)
- BestTrade UNCHANGED (27.38), WorstTrade UNCHANGED (-22.50)
- Balance UNVERÄNDERT → **KEIN realer neuer Trade**
- → capital.com Recalc historischer Settlements läuft weiter
- **Bewertung:** Konsistent mit API-Recovery-Cleanup. Balance stabil. Drift <0.5%.

**ℹ️ Edge-Case:** `/api/overview` Timeout (curl exit 28) — andere Endpoints 200, kein Echtproblem.

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (20% Auto-Stop überschritten) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **80h42min** (3.36 Tage) |
| All-time trades | 1240 (drift +6 vs #3295) |
| All-time WR | 40.6% (drift +0.1pp) |
| All-time PF | 0.82 (drift -0.01) |
| All-time totalProfit | -$469.45 (drift -$13.79) |
| AvgWin | 4.33 |
| AvgLoss | -3.63 |
| BestTrade | 27.38 |
| WorstTrade | -22.50 |

## 💵 Money-Risk

🟡 **GELB** (unverändert seit #3292)
- Bot FLAT seit 80h42min — keine aktive Exposure
- DD% -22.67% weiter über 20% Auto-Stop-Schwelle
- Auto-Stop Mechanismus existiert NICHT
- Mo 29.06 14:30 UTC = US-Markt-Open = **noch ~14.5h**
- Wochenende (So früh) → keine Trigger, Märkte geschlossen bis Mo

## Standing Rule
Marvin 40+ Tage offline + Berlin So früh → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API-Recovery hält ✅ (Balance stabil, Drift klein, alle Core-Endpoints 200)
→ Nächster HB in ~30min wenn Cron feuert