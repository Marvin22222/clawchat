# HB #3309 — 07:56 UTC So 28.06.2026 (09:56 CEST)

## Trading Bot Status
- **API Health:** ✅ 200 (59ms)
- **Open Trades:** 0 (FLAT, hasSession:true) — Bot FLAT seit ~85h
- **Balance:** $773.35 stabil
- **Closed-Trades 1d:** 0
- **All-Time Metrics:** 1243 trades, PF 0.80, WR 40.4%, totalProfit -$522.51, losingTrades 736

## Counter-Drift vs #3308 (07:26 UTC, 30min)
- totalTrades: 1242 → 1243 (+1)
- losingTrades: 735 → 736 (+1)
- totalProfit: -$514.74 → -$522.51 (-$7.77)
- PF: 0.81 → 0.80 (-0.01)
- Balance: $773.35 unverändert
- **Diagnose:** capital.com Counter-Reaggregation, kein realer Trade (closed-trades 1d=0)

## ⚠️ Anomalien
- **Metrics langsam:** 3149ms (vs. normal ~200ms) — wie bereits #3306, capital.com Endpoint langsam aber funktional. Kein Crash.

## Money-Risk: 🟢 KEIN
- Bot FLAT, kein offenes Exposure
- Wochenende (Sonntag Vormittag Berlin)
- Kein Echtgeld-Modus aktiv

## Aktion
**Keine** — OBSERVE-MODE
- Marvin 40+ Tage offline
- Sonntag Vormittag → kein Notify möglich (Standing Rule)
- US-Markt-Open Mo 14:30 UTC = ~30.5h entfernt
- Auto-Stop HARD = Prio-1 bei User-Return

## Nächster Heartbeat
~08:26 UTC (in ~30min, cron-job)