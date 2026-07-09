# HB #3308 — 2026-06-28 07:26 UTC / 09:26 CEST Berlin So 28.06 — cron-event — **OBSERVE-MODE, kein User-Notify**

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ (unverändert seit #3272!) |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (über 20% Auto-Stop fehlt) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **~84h+** (3.5+ Tage) |
| All-time trades | **1243** |
| All-time WR | 40.4% |
| All-time PF | 0.80 |
| All-time totalProfit | **-$522.51** |
| losingTrades | 736 |
| winningTrades | 502 |

## 🔍 API-Snapshot #3308 vs #3307

| Endpoint | #3307 (06:56) | **#3308 (07:26)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK** | ✅ stabil |
| `/api/trades` | count:0 | **count:0** | ✅ stabil |
| `/api/balance` | $773.35 | **$773.35** | ✅ stabil |
| `/api/metrics` totalTrades | 1242 | **1243** | ⚠️ Drift +1 |
| `/api/metrics` totalProfit | -$514.74 | **-$522.51** | ⚠️ Drift -$7.77 |
| `/api/metrics` losingTrades | 735 | **736** | ⚠️ Drift +1 |
| `/api/metrics` winningTrades | 502 | **502** | = |
| `/api/metrics` WR | 40.4% | **40.4%** | = |
| `/api/metrics` PF | 0.81 | **0.80** | = |
| `/api/closed-trades?days=1` | 0 | **0** | ✅ bestätigt |
| `/api/closed-trades?days=7` | 43 (PF 0.48, -$92.15) | **43 (PF 0.48, -$92.15)** | ✅ stabil |

## 🚩 METRIKS-DRIFT #2 in 24h (Re-Count, kein realer Trade)
- totalTrades 1242 → **1243** (+1)
- losingTrades 735 → **736** (+1)
- totalProfit -$514.74 → **-$522.51** (-$7.77)
- **Balance UNVERÄNDERT $773.35** → keine echte Realisierung
- **closed-trades 1d = 0, 7d = 43** bestätigt → **kein realer Trade in den letzten 24h**
- capital.com counter re-aggregation (Settlement-Adjust / Dedupe historischer Trades)
- Pattern: gleicher Drift wie #3307, gewinnt-Trades counter stabil, Verlust-Counter inkrementiert
- **PF 0.80 stabil unter 1.0 → systematisches Underperforming**

## 💵 Money-Risk

🟢 **KEIN** (Bot FLAT 84h+ → keine aktive Exposure)
- Bot FLAT seit 3.5+ Tagen
- So Vormittag Berlin (09:26 CEST) → Märkte geschlossen
- **Mo 29.06 14:30 UTC = US-Markt-Open = noch ~31h entfernt**
- ⚠️ 20% Auto-Stop fehlt weiterhin — kritisch wenn Mo US-Markt öffnet
- ⚠️ Wochenende-Tiefpunkt: Kein Mensch kann eingreifen, Marvin 40+ Tage offline

## 🖥️ System Health (OpenClaw Host)

| Metric | Wert | Status |
|---|---|---|
| Uptime | 25d 19h42min | ✅ stabil |
| Load | 0.51 / 0.37 / 0.37 | ✅ idle |
| Memory used | 2.0Gi / 7.7Gi (26%) | ✅ healthy |
| Disk / | 97G / 232G (42%) | ✅ healthy |

## Standing Rule
Marvin 40+ Tage offline + Berlin So 09:26 (Vormittag) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API stabil, alle Core-Endpoints 200 OK, Session aktiv
→ Counter-Drift +1 Loss (Re-Count Verhalten) → kein realer Trade (1d=0 bestätigt)
→ System-Ressourcen alle grün
→ Nächster HB in ~30min wenn Cron feuert (HB #3309)

## 🔴 7 Prio bei User-Return
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **dringend vor Mo 29.06 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06, durch API-Recovery sichtbar gemacht)
4. 🚨 capital.com counter-drift analysieren (Reaggregation, mehrtägig beobachtet, jetzt 2. Drift-Event)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)