# Heartbeat #3318 — 2026-06-28 13:28 UTC

## Trading Bot Status
- Health: OK ✅
- Balance: $773.35 (stabil, unverändert seit 04:56 UTC #3272 = ~8.5h)
- Open Trades: 0 (FLAT)
- Letzter Real-Trade: 2026-06-24 (Mi) 15:14 UTC → AMZN +$15.55
- Tage flach: ~2.92 Tage (70h12min)

## Performance
- All-Time: 1249 trades (+9 vs #3312), WR 40.4%, totalProfit -$542.73
- PF All-Time: 0.80 → unter 1.0, Verluststrategie strukturell
- 7d: 43 Trades, -$92.15, WR 37.2%, PF 0.48 (16W/27L) — UNVERÄNDERT
- 24h: 0 trades ✅

## 🚩 METRIKS-DRIFT (3.5h seit #3312)
- trades: 1240 → **1249 (+9)**
- totalProfit: -$529.25 → **-$542.73 (-$13.48)**
- losingTrades: 737 → 740 (+3)
- winningTrades: 498 → 504 (+6)
- WR: 40.2% → 40.4% (+0.2pp)
- PF: 0.80 → 0.80 (stabil)
- closed-trades 1d = 0 → **KEIN realer Trade** → capital.com Counter-Reaggregation (Settlement-Adjust / Dedupe)
- 7d-closed UNVERÄNDERT (43, -$92.15) → innerhalb rolling window keine Drift
- Balance $773.35 stabil → Realität unverändert

## ⚠️ METRICS-RESPONSE-TIME 3162ms
- Slow (vergleichbar #3312 3055ms, #3306 3003ms)
- Daten kommen durch, kein Crash
- /api/health + /api/trades normal schnell (76ms, 191ms)
- Nur /api/metrics slow → vermutlich capital.com Backend-Query

## Symbol-Performance (7d, unverändert seit gestern)
- ✅ ETHUSD: 5/5, +$13.61, WR 80% (best)
- ⚠️ MSTR: 8/8, -$60.09, WR 0% (worst — Strategie-Issue, hard-blacklisten)
- ⚠️ NVDA: 3, -$19.95, WR 33%
- ⚠️ TSLA: 6, -$14.30, WR 50%
- ⚠️ BTCUSD: 8, -$5.68, WR 25%

## Money-Risk
- 🟢 KEIN — Bot FLAT, Weekend, US-Markt closed
- Auto-Stop CONDITION weiter ERFUELLT (DD% -22.67%, +2.67pp über 20%)
- Mechanismus existiert NICHT → OBSERVE-MODE PFLICHT

## Nächste Chance (US-Markt)
- Mo 29.06 2026 13:00 UTC Pre-Market
- Mo 29.06 2026 14:30 UTC Regular Session Open
- → **~25h entfernt** (kritischer Point: Auto-Stop HARD fehlt!)

## Status Update vs. #3317 (12:57)
- Δ 30min: keine Änderung außer Counter-Reaggregation
- Mode: OBSERVE (kein Notify — Marvin 40+ Tage offline)
- API voll funktional, Daten konsistent
- Bot FLAT seit 70h12min → strukturelle Ruhephase

## 7 Prio bei User-Return (unverändert)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, **dringend vor Mo 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall 27.06!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06)
4. 🚨 capital.com counter-drift analysieren (+9 trades in 3.5h ohne Real-Trade!)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)