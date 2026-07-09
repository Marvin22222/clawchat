## HB #3325 (17:56 UTC / 19:56 CEST So 28.06) — cron-event

**API-Status (alle 200):**
- /api/health 200 OK ✅
- /api/trades 0 Pos, hasSession:true ✅ (Bot FLAT ~73h, stabil)
- /api/balance $773.35 stabil ✅
- /api/closed-trades?days=30 → 359 trades, last 2026-06-24 15:14 (AMZN +$15.55)
- /api/metrics → totalTrades 1264, totalProfit -$563.74, WR 39.9, PF 0.79, 504/755

**Counter-Drift vs #3322 (90min):**
- totalTrades 1260→1264 (+4) — weiter capital.com counter drift
- totalProfit -$575.49 → -$563.74 (+$11.75) ← positiver Drift (Recalc)
- WR 39.9 stabil, PF 0.79 stabil
- losingTrades 752→755 (+3), winningTrades 503→504 (+1)
- Balance $773.35 unverändert
- **long-term: seit #3312 (6h) +25 trades / -$59.64**

**Money-Risk: 🟢 KEIN** — Bot FLAT, So Abend Berlin, US-Markt closed, OBSERVE-MODE.

**US-Markt-Open Mo 29.06 14:30 UTC = ~20.6h entfernt** 
- Bei Open: Bot könnte wieder aktiv werden (sofern Session aktiv)
- OHNE Auto-Stop HARD (Prio-1 für User-Return): Weiteres Verlust-Risiko bei schlechter Strategie

**Standing Rule:** Marvin 40+ Tage offline + So Nachmittag → kein Notify möglich (auch bei DD -22.67%, WR 39.9%, PF 0.79 — nicht akut, sondern chronisch).

**Mode: OBSERVE** | **Notify: false**
