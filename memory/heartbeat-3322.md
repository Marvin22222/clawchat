## HB #3322 (16:26 UTC / 18:26 CEST So 28.06) — cron-event

**API-Status (alle 200):**
- /api/health 200 OK ✅
- /api/trades 0 Pos, hasSession:true ✅ (Bot FLAT ~72.5h)
- /api/balance $773.35 stabil ✅
- /api/closed-trades?days=1 → 0 trades ✅
- /api/metrics → totalTrades 1260, totalProfit -$575.49

**Counter-Drift vs #3321 (30min):**
- totalTrades 1251→1260 (+9) ← größerer Sprung als üblich
- totalProfit -$558.05 → -$575.49 (-$17.44) — weiter Verlust-Drift
- losingTrades 747→752 (+5), winningTrades 501→503 (+2)
- WR 40.0→39.9 (-0.1pp), PF 0.79 stabil
- Balance $773.35 stabil → Realität unverändert

**Drift-Pattern:**
- capital.com counter driftet weiter bidirektional
- Jetzt +9 trades in 30min — über normaler Erwartung (real keine Trades heute)
- Dedupe/Recalc-Issue bestätigt, persistent
- 7d-Rolling bleibt stabil (rolling window andere Quelle)

**Money-Risk: 🟢 KEIN** — Bot FLAT 72h+, So Abend Berlin, US-Markt closed, OBSERVE-MODE.

**Standing Rule:** Marvin 40+ Tage offline + So Nachmittag → kein Notify möglich.

**US-Markt-Open Mo 29.06 14:30 UTC = ~22.1h entfernt** — Auto-Stop HARD fehlt weiterhin (Prio-1 bei User-Return).