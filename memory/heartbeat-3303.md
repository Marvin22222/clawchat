## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ (unverändert) |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (über 20% Auto-Stop) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **82h+** (3.4+ Tage) |
| All-time trades | **1238** (war 1240 in #3297 — Backfill/Recount) |
| All-time WR | 40.6% |
| All-time PF | 0.81 |
| All-time totalProfit | **-$498.00** (vs -$467 in #3297 — Recount-Drift) |

## 📊 Metrics-Drift erkannt (KEIN Action-Grund)
- totalTrades: 1240 → **1238** (-2)
- totalProfit: -$467 → **-$498** (-$31)
- Balance: $773.35 unverändert → **Recount im metrics endpoint**, keine echten neuen Losses
- Hinweis: Möglich dass Backfill/Reconciliation offene/geschlossene Trades neu klassifiziert
- Solange Balance stabil → nur beobachten

## 💵 Money-Risk

🟡 **GELB** (unverändert seit #3292)
- Bot FLAT seit 82h+ — keine aktive Exposure
- DD% -22.67% weiter über 20% Auto-Stop-Schwelle
- Mo 29.06 14:30 UTC = US-Markt-Open = **noch ~11h**
- Wochenende (So tief) → keine Trigger, Märkte geschlossen bis Mo

## Standing Rule
Marvin 40+ Tage offline + Berlin So 03:26 → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API-Recovery hält ✅ (Balance stabil, alle Core-Endpoints 200)
→ Nächster HB in ~30min wenn Cron feuert
