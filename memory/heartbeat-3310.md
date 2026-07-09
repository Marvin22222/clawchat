# HB #3310 — 07:57 UTC So 28.06.2026 (09:57 CEST)

## Trading Bot Status
- **API Health:** ✅ 200 (schnell)
- **Open Trades:** 0 (FLAT, hasSession:true) — Bot FLAT seit ~85h
- **Balance:** $773.35 stabil
- **Closed-Trades 1d:** 0
- **All-Time Metrics:** 1243 trades, PF 0.80, WR 40.3%, totalProfit -$533.03, losingTrades 737

## Counter-Drift vs #3309 (07:26 UTC, 31min)
- totalTrades: 1243 → 1243 (±0)
- losingTrades: 736 → 737 (+1)
- totalProfit: -$522.51 → -$533.03 (-$10.52)
- PF: 0.80 → 0.80 (±0)
- Balance: $773.35 unverändert
- **Diagnose:** capital.com Counter-Reaggregation (kein realer Trade, closed-trades 1d=0)

## 7d Performance Check
- 43 closed trades in 7d
- totalProfit -$92.15, WR 37.2%, PF 0.48
- → weiterhin rote Phase, aber kein Echtgeld-Modus

## Money-Risk: 🟢 KEIN
- Bot FLAT, kein offenes Exposure
- Wochenende (Sonntag Vormittag Berlin)
- Kein Echtgeld-Modus aktiv
- Märkte geschlossen

## Aktion
**Keine** — OBSERVE-MODE
- Marvin 40+ Tage offline
- Sonntag Vormittag → kein Notify (Standing Rule)
- US-Markt-Open Mo 14:30 UTC = ~30.5h entfernt
- Auto-Stop HARD = Prio-1 bei User-Return

## Nächster Heartbeat
~08:27 UTC (in ~30min, cron-job)