# Heartbeat #2837 — 2026-06-18 07:56:20 UTC (09:56 Berlin Do 18.06)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule: no notify, no SSH)

## Quick Check (curl)
- `GET /api/health` → `{"status":"ok"}` ✅
- `GET /api/balance` → **$881.70**
- `GET /api/open-trades` → 3 open, alle in Profit:
  - NVDA SELL: +$15.73 (+10.33%) @ 206.295
  - TSLA SELL: +$3.55 (+3.69%) @ 397.78
  - AMZN SELL: +$19.17 (+13.37%) @ 239.39
  - Total unrealized PnL: **+$38.45**
- `GET /api/closed-trades?days=1` → 19 closed, PnL -$61.71, WR 31.6%, PF 0.09
- `GET /api/closed-trades?days=7` → 98 closed, PnL -$164.74, WR 34.7%, PF 0.47
- `GET /api/metrics` (All-Time) → 1313 trades, WR 40.1%, PF 0.8, totalProfit **-$547.14**

## Delta vs HB #2836 (30min)
- Balance: $881.72 → $881.70 (Δ -$0.02)
- Open PnL: +$38.46 → +$38.45 (Δ -$0.01)
- 0 neue Trades, keine Schließungen
- US-Pre-Market, EU-Session aktiv

## Beobachtung
- Open Positions stabil in Profit
- Closed-24h weiterhin sehr schwach (PF 0.09) — gleiches Bild wie HB #2836
- 7-Tage-Trend: Bot verliert -$164.74 (PF 0.47) — Tendenz unverändert
- All-Time: -$547.14, WR 40.1% — Bot im Long-Term Negativ-Trend
- Keine Rate Limit Errors, Health OK, Session aktiv

## Decision
**HEARTBEAT_OK** — Status stabil, keine signifikante Veränderung, alle Open Positions in Profit. Standing Rule hält (Marvin offline, kein Notify-Trigger).
Nächste HB in ~30 min.