# Heartbeat #3228 — 2026-06-25 21:26 UTC

**Mode:** OBSERVE (Marvin 40+ Tage offline)

## Bot Status
- Health: ✅ OK
- Balance: $773.35 (Δ $0.00 vs #3227)
- Open Positions: 0 (FLAT)
- DD: -22.67% (Tag 13+, > 20% Auto-Stop-Schwelle)
- Letzter Trade: AMZN +$15.55 @ 2026-06-24 15:14:26 UTC
- Bot FLAT seit: 30h11min

## All-Time Metrics
- Total Trades: 1217 (vs 1236 in #3227 — Backend-Konsolidierung -19)
- Win Rate: 39.7% (-0.1pp vs #3227)
- Profit Factor: 0.76 (unverändert)
- Total Profit: -$638.01

## API Health
- /api/health ✅ 200
- /api/overview ✅ 200 (schnell, keine Timeout)
- /api/balance ✅ 200
- /api/metrics ✅ 200
- /api/trades ✅ 200 (0 open)
- /api/closed-trades ✅ 200

## Trend
- Stille Marktphase setzt sich fort
- Kein neuer Trade
- Keine Action nötig

## Alerts (laufend)
- 🔴 DD > 20% ohne Auto-Stop (Tag 13)
- 🔴 GitHub PAT hardcoded Tag 13+
- 🟡 Overview vs Metrics Discrepanz (1217 vs 2316)

## Mode-Begründung
- Marvin 40+ Tage offline → Standing Rule
- Berlin Werktag spät (23:26 CEST Do) → kein User-Notify

**→ HEARTBEAT_OK**