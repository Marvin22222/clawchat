# Heartbeat #3229 — 2026-06-25 22:56 UTC (00:56 CEST Fr 26.06)

**Mode:** OBSERVE (Marvin 40+ Tage offline)

## Bot Status
- Health: ✅ OK
- Balance: $773.35 (Δ $0.00 vs #3228)
- Open Positions: 0 (FLAT)
- DD: -22.67% (Tag 13+, > 20% Auto-Stop-Schwelle)
- Equity = Balance = $773.35
- Letzter Trade: AMZN +$15.55 @ 2026-06-24 15:14:26 UTC
- Bot FLAT seit: **31h42min** (vs #3228 30h11min, +1h31min)

## All-Time Metrics
- Total Trades: 1216 (vs 1217 in #3228 — Δ -1, Backend-Konsolidierung)
- Win Rate: 39.6% (vs 39.7% #3228, -0.1pp)
- Profit Factor: 0.76 (unverändert)
- Total Profit: -$644.24 (vs -$640.74 in state #3228, -$638.01 in #3228 log — Re-Count)
- Avg Win: $4.14 | Avg Loss: -$3.62
- Best: +$27.38 | Worst: -$22.50
- Win/Loss: 482/729 (vs 482/728 #3228)

## 7d Window
- 43 trades (vs 43 #3228, unverändert)
- WR 37.2% (vs 39.1% #3228 — Re-Count)
- PF 0.48 (vs 0.51 #3228 — Re-Count)
- Total: -$92.15 (unverändert)
- Best 7d: TSLA +$17.09 | Worst 7d: TSLA -$22.50
- AMZN +$15.55 (2026-06-24 15:14) weiterhin Top-Trade im 7d-Fenster

## API Health
- /api/health ✅ 200
- /api/balance ✅ 200
- /api/trades ✅ 200 (0 open)
- /api/closed-trades ✅ 200 (43 trades, 7d)
- /api/metrics ✅ 200

## Trend
- Stille Marktphase setzt sich fort (31h42min FLAT)
- Kein neuer Trade seit AMZN-Close
- Kein Signal-Aufkommen
- Keine Action nötig

## Alerts (laufend)
- 🔴 DD -22.67% > 20% Auto-Stop-Schwelle (Tag 13) — Mechanismus fehlt weiterhin
- 🔴 GitHub PAT hardcoded Tag 13+ — KRITISCH Security, nicht rotiert
- 🟢 Bot FLAT seit 31h42min — keine Exposure, keine Risiko
- 🟡 Backend-Re-Count: 1217 → 1216 trades (Δ -1) — known issue
- 🟡 7d PF 0.48 strukturell rot (kein Trendwechsel)

## Mode-Begründung
- Marvin 40+ Tage offline → Standing Rule
- Berlin Late Night nach Mitternacht (00:56 CEST Fr 26.06) → kein User-Notify
- Bot stable, keine Eskalation nötig

**→ HEARTBEAT_OK**