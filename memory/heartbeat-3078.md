# Heartbeat #3078 — 2026-06-21 21:56 UTC (23:56 Berlin)

## Checks
- tradingbot: GET /api/health → ok; /api/trades → 0 open
- /api/metrics → balance $866.27, all-time PnL -$626.40, WR 39.5%, PF 0.76
- /api/closed-trades?days=7 → 62 trades, 7d PnL -$113.77, PF 0.49

## Delta vs #3077 (vor 2h)
- Balance unverändert $866.27
- All-time PnL -$626.40 (vs -$635.50 → +$9.10 reconciliation drift UP, capital.com passt DB an)
- 7d PnL -$113.77 (vs -$118.26 → leicht verbessert, aber PF 0.49 bleibt TERRIBLE)
- Last trade weiterhin 2026-06-18 10:31 UTC → flat jetzt ~83h (3.5 Tage)
- Open positions: 0

## Status
- OBSERVE-MODE (Marvin offline, später Sonntag-Abend Berlin)
- Kein neuer Trade, keine Eskalation
- Nichts zu notifyen

## Decision
- Kein Notify → still bleiben
- HEARTBEAT_OK
