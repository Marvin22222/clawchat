# HB #3304 — 2026-06-28 04:56 UTC / 06:56 CEST Berlin So 28.06 — cron-event — **OBSERVE-MODE, kein User-Notify**

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ (unverändert seit #3272 04:56 UTC!) |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (über 20% Auto-Stop, Mechanismus fehlt) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **~82h** (3.4 Tage) |
| All-time trades | **1239** (Δ +1 vs #3303) |
| All-time WR | 40.4% (vs 40.7% #3303) |
| All-time PF | 0.81 (vs 0.82 #3303) |
| All-time totalProfit | **-$512.74** (vs -$498 #3303, Δ -$14.74) |

## 🔍 API-Snapshot #3304 vs #3303

| Endpoint | #3303 (03:26) | **#3304 (04:56)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK** | ✅ stabil |
| `/api/trades` | count:0, hasSession:true | **count:0, hasSession:true** | ✅ stabil |
| `/api/balance` | $773.35 | **$773.35** | ✅ stabil |
| `/api/metrics` | 1238 trades, -$498.00 | **1239 trades, -$512.74** | ⚠️ Drift +1 / -$14.74 |
| `/api/closed-trades?days=1` | 0 trades | **0 trades** | ✅ bestätigt |

## 🚩 METRIKS-DRIFT (Counter-Re-Count, kein realer Trade)
- totalTrades 1238 → **1239** (+1)
- totalProfit -$498 → **-$512.74** (-$14.74)
- losingTrades 729 → **733** (+4) ⚠️
- winningTrades 504 → **501** (-3)
- WR 40.7% → **40.4%** (-0.3pp)
- PF 0.82 → **0.81** (-0.01)
- avgWin $4.29 → **$4.28**
- avgLoss -$3.63 → **-$3.62**
- **Balance UNVERÄNDERT $773.35** → keine echte Realisierung
- **closed-trades 1d = 0** bestätigt → **kein realer Trade in den letzten 24h**
- capital.com counter re-aggregation (Settlement-Adjust / Dedupe historischer Trades)
- **PF stabil unter 1.0 → systematisches Underperforming**

## 💵 Money-Risk

🟢 **KEIN** (Bot FLAT 82h+ → keine aktive Exposure)
- Bot FLAT seit 3.4 Tagen
- So tiefe Nacht Berlin (06:56 CEST) → Märkte geschlossen
- **Mo 29.06 14:30 UTC = US-Markt-Open = noch ~33.5h entfernt**
- ⚠️ 20% Auto-Stop fehlt weiterhin — kritisch wenn Mo US-Markt öffnet
- ⚠️ Wochenende-Tiefpunkt: Kein Mensch kann eingreifen, Marvin 40+ Tage offline

## Standing Rule
Marvin 40+ Tage offline + Berlin So 06:56 (tiefer Morgen) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API stabil, alle Core-Endpoints 200 OK, Session aktiv
→ Counter-Drift ist normales Re-Count-Verhalten, kein realer Trade
→ Nächster HB in ~30min wenn Cron feuert (HB #3305)

## 🔴 7 Prio bei User-Return (AKTUALISIERT)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **dringend vor Mo 29.06 14:30 UTC!**)
2. 🚨 capital.com Session-Refresh debuggen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06, resolved)
4. 🚨 capital.com counter-drift analysieren (Reaggregation, mehrtägig beobachtet)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)