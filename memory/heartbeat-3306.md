# HB #3306 — 2026-06-28 06:26 UTC / 08:26 CEST Berlin So 28.06 — cron-event — **OBSERVE-MODE, kein User-Notify**

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ (unverändert seit #3272!) |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (über 20% Auto-Stop fehlt) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **~84h** (3.5 Tage) |
| All-time trades | **1241** |
| All-time WR | 40.4% |
| All-time PF | 0.81 |
| All-time totalProfit | **-$518.18** |
| losingTrades | 735 |
| winningTrades | 501 |

## 🔍 API-Snapshot #3306 vs #3305

| Endpoint | #3305 (05:26) | **#3306 (06:26)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK (82ms)** | ✅ stabil |
| `/api/trades` | count:0, hasSession:true | **count:0, hasSession:true** | ✅ stabil |
| `/api/balance` | $773.35 | **$773.35** | ✅ stabil |
| `/api/metrics` totalTrades | 1238 | **1241** | ⚠️ Drift +3 |
| `/api/metrics` totalProfit | -$510.74 | **-$518.18** | ⚠️ Drift -$7.44 |
| `/api/metrics` losingTrades | 732 | **735** | ⚠️ Drift +3 |
| `/api/metrics` winningTrades | 501 | **501** | = |
| `/api/metrics` WR | 40.5% | **40.4%** | ⚠️ -0.1pp |
| `/api/metrics` PF | 0.81 | **0.81** | = |
| `/api/closed-trades?days=1` | 0 | **0** | ✅ bestätigt |
| `/api/closed-trades?days=7` | 43 (PF 0.48) | **43 (PF 0.48, -$92.15)** | ✅ stabil |

## 🚩 METRIKS-DRIFT (Re-Count, kein realer Trade)
- totalTrades 1238 → **1241** (+3)
- totalProfit -$510.74 → **-$518.18** (-$7.44)
- losingTrades 732 → **735** (+3)
- WR 40.5% → **40.4%** (-0.1pp)
- **Balance UNVERÄNDERT $773.35** → keine echte Realisierung
- **closed-trades 1d = 0, 7d = 43** bestätigt → **kein realer Trade in den letzten 24h**
- capital.com counter re-aggregation (Settlement-Adjust / Dedupe historischer Trades)
- **PF 0.81 stabil unter 1.0 → systematisches Underperforming**
- ⚠️ /api/metrics Response-Time heute langsamer (3003ms in #3305, jetzt normal)

## 💵 Money-Risk

🟢 **KEIN** (Bot FLAT 84h+ → keine aktive Exposure)
- Bot FLAT seit 3.5 Tagen
- So Vormittag Berlin (08:26 CEST) → Märkte geschlossen
- **Mo 29.06 14:30 UTC = US-Markt-Open = noch ~32h entfernt**
- ⚠️ 20% Auto-Stop fehlt weiterhin — kritisch wenn Mo US-Markt öffnet
- ⚠️ Wochenende-Tiefpunkt: Kein Mensch kann eingreifen, Marvin 40+ Tage offline

## 🖥️ System Health (OpenClaw Host)

| Metric | Wert | Status |
|---|---|---|
| Uptime | 25d 18h43min | ✅ stabil |
| Load | 0.30 / 0.35 / 0.40 | ✅ idle |
| Memory used | 2.0Gi / 7.7Gi (26%) | ✅ healthy |
| Swap used | 481Mi / 8.0Gi (6%) | ✅ healthy |
| Disk / | 97G / 232G (42%) | ✅ healthy |

## Standing Rule
Marvin 40+ Tage offline + Berlin So 08:26 (Vormittag) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API stabil, alle Core-Endpoints 200 OK, Session aktiv (post-Recovery #3293)
→ Counter-Drift ist normales Re-Count-Verhalten, kein realer Trade
→ System-Ressourcen alle grün
→ Nächster HB in ~30min wenn Cron feuert (HB #3307)

## 🔴 7 Prio bei User-Return
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **dringend vor Mo 29.06 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06, durch API-Recovery sichtbar gemacht)
4. 🚨 capital.com counter-drift analysieren (Reaggregation, mehrtägig beobachtet)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)