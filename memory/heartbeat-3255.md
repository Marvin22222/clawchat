# Heartbeat #3255 — 2026-06-26 17:56 UTC (19:56 CEST Berlin Fr)

**Mode:** OBSERVE (Marvin 40+ Tage offline — Standing Rule)
**Status:** ✅ Stable — Bot FLAT, kein Notify

## API Health Check (17:56:XX UTC)
- `/api/health` → HTTP 200 ✅
- `/api/trades` → `{"count":0,"trades":[]}` ✅
- `/api/balance` → `{"balance":773.35}` ✅
- `/api/metrics` → 1221 trades, PF 0.76, WR 39.9%, totalProfit -$641.27 ✅
- `/api/closed-trades?days=1` → 0 trades ✅

## Bot Status (vs HB #3254, +60min)
- **Balance:** $773.35 → $773.35 (Δ $0.00) — UNVERÄNDERT
- **Open Positions:** 0 (FLAT seit 2026-06-24 15:14 UTC)
- **Flat Duration:** 49.70h → **50.70h** (+60min, 2.11 Tage)
- **DD%:** -22.67% (stabil, > 20% Auto-Stop-Schwelle Tag 14+)

## Metrics Counter-Roll-over (vs HB #3254)
- Total Trades: 1218 → 1221 (+3) — Counter-Re-Count, kein realer Trade
- winningTrades: 487 → 487 (stabil)
- losingTrades: 728 → 729 (+1)
- totalProfit: -$645.62 → -$641.27 (+$4.35) — API-Reklassifizierung
- PF: 0.76 → 0.76 (stabil)
- WR: 39.9% → 39.9% (stabil)
- avgWin: 4.14 → 4.15, avgLoss: -3.66 → -3.65
- Balance (live) stabil bei $773.35 — Counter-Drift, kein realer P&L

## Beobachtungen
- Wochenende-Setting bestätigt (Fr Abend Berlin): Bot bleibt FLAT
- Wochenende-Typical: Forex/Crypto deutlich reduziert, Equity-Märkte geschlossen
- Erwartung: Mo 29.06.2026 Wiedereröffnung (CEST Marktöffnung)
- All-time Metrics weiter strukturell konstant
- Avg Win $4.15 vs Avg Loss -$3.65 → Payoff-Ratio 1.14:1

## Alte Alerts (unverändert seit #3254)
- 🟡 DD -22.67% > 20% Auto-Stop-Schwelle (Tag 14+, Mechanismus fehlt)
- 🚨 GitHub PAT hardcoded (Tag 14+, NICHT rotiert)
- 🟢 Bot FLAT 50.70h → keine akute Risiko-Exposure
- 🟢 Keine neuen Signale über 2+ Tage — Bot idle, keine Errors, keine 429s

## Standing Rule
- Marvin 40+ Tage offline
- Berlin 19:56 Fr Abend (außerhalb Arbeitszeit)
- **OBSERVE-MODE PFLICHT** → kein User-Notify

## Action Items (4 Prio bei User-Return, unverändert)
1. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
2. Auto-Stop implementieren (DD > 20% Hard-Pause)
3. TP-Bug fixen (AMD/META)
4. MSTR hard-blacklisten (4/4 Loss in 7d)

## Next Check
~30min → HB #3256 (18:26 UTC)