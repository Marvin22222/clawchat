## HB #3321 (15:26 UTC / 17:26 CEST So 28.06) — cron-event

**API-Status (alle 200):**
- /api/health 200 OK ✅
- /api/trades 0 Pos, hasSession:true ✅ (Bot FLAT ~72h)
- /api/balance $773.35 stabil ✅
- /api/closed-trades?days=1 → 0 trades ✅
- /api/closed-trades?days=7 → 43 trades stabil

**Counter-Drift vs #3320 (30min):**
- totalTrades 1249→1251 (+2)
- totalProfit -$571.77 → -$558.05 (+$13.72 — capital.com Re-Count, Bidirektional)
- losingTrades 742→747 (+5), winningTrades 502→501 (-1)
- Balance stabil $773.35 → Realität unverändert

**Money-Risk: 🟢 KEIN** — Bot FLAT 72h+, So Nachmittag Berlin, OBSERVE-MODE.

**Standing Rule:** Marvin 40+ Tage offline + So Nachmittag → kein Notify möglich.

**US-Markt-Open Mo 29.06 14:30 UTC = ~23.1h entfernt** — Auto-Stop HARD fehlt weiterhin (Prio-1 bei User-Return).
