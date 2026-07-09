# HB #3305 — 2026-06-28 05:26 UTC / 07:26 CEST Berlin So 28.06 — cron-event — **OBSERVE-MODE, kein User-Notify**

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ (unverändert seit #3272!) |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (über 20% Auto-Stop fehlt) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **~83h** (3.5 Tage) |
| All-time trades | **1238** |
| All-time WR | 40.5% |
| All-time PF | 0.81 |
| All-time totalProfit | **-$510.74** |

## 🔍 API-Snapshot #3305 vs #3304

| Endpoint | #3304 (04:56) | **#3305 (05:26)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK** | ✅ stabil |
| `/api/trades` | count:0, hasSession:true | **count:0, hasSession:true** | ✅ stabil |
| `/api/balance` | $773.35 | **$773.35** | ✅ stabil |
| `/api/metrics` totalTrades | 1239 | **1238** | ⚠️ Drift -1 |
| `/api/metrics` totalProfit | -$512.74 | **-$510.74** | ⚠️ Drift +$2.00 |
| `/api/metrics` losingTrades | 733 | **732** | ⚠️ Drift -1 |
| `/api/metrics` winningTrades | 501 | **501** | = |
| `/api/metrics` WR | 40.4% | **40.5%** | ⚠️ +0.1pp |
| `/api/metrics` PF | 0.81 | **0.81** | = |
| `/api/closed-trades?days=1` | 0 | **0** | ✅ bestätigt |
| `/api/closed-trades?days=7` | 43 | **43** | ✅ bestätigt |

## 🚩 METRIKS-DRIFT (Re-Count, kein realer Trade)
- totalTrades 1239 → **1238** (-1)
- totalProfit -$512.74 → **-$510.74** (+$2.00)
- losingTrades 733 → **732** (-1)
- WR 40.4% → **40.5%** (+0.1pp)
- **Balance UNVERÄNDERT $773.35** → keine echte Realisierung
- **closed-trades 1d = 0, 7d = 43** bestätigt → **kein realer Trade in den letzten 24h**
- capital.com counter re-aggregation (Settlement-Adjust / Dedupe historischer Trades)
- **PF 0.81 stabil unter 1.0 → systematisches Underperforming**
- 🔄 Gegen #3303→#3304 (+1 trade) und jetzt -1 = oszillierender Counter, kein Trend

## 💵 Money-Risk

🟢 **KEIN** (Bot FLAT 83h+ → keine aktive Exposure)
- Bot FLAT seit 3.5 Tagen
- So tiefe Nacht Berlin (07:26 CEST) → Märkte geschlossen
- **Mo 29.06 14:30 UTC = US-Markt-Open = noch ~33h entfernt**
- ⚠️ 20% Auto-Stop fehlt weiterhin — kritisch wenn Mo US-Markt öffnet
- ⚠️ Wochenende-Tiefpunkt: Kein Mensch kann eingreifen, Marvin 40+ Tage offline

## 🖥️ System Health (OpenClaw Host)

| Metric | Wert | Status |
|---|---|---|
| Uptime | 25d 17h | ✅ stabil |
| Load | 0.37 / 0.40 / 0.37 | ✅ idle |
| Memory used | 2.0Gi / 7.7Gi (26%) | ✅ healthy |
| Swap used | 481Mi / 8.0Gi (6%) | ✅ healthy |
| Disk / | 97G / 232G (42%) | ✅ healthy |

## Standing Rule
Marvin 40+ Tage offline + Berlin So 07:26 (tiefer Morgen) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API stabil, alle Core-Endpoints 200 OK, Session aktiv
→ Counter-Drift ist normales Re-Count-Verhalten, kein realer Trade
→ System-Ressourcen alle grün
→ Nächster HB in ~30min wenn Cron feuert (HB #3306)

## 🔴 7 Prio bei User-Return
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **dringend vor Mo 29.06 14:30 UTC!**)
2. 🚨 capital.com Session-Refresh debuggen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06, resolved)
4. 🚨 capital.com counter-drift analysieren (Reaggregation, mehrtägig beobachtet)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)
