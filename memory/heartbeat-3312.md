# Heartbeat #3312 — 2026-06-28 09:56 UTC (So 11:56 CEST Berlin)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, So Mittag Berlin)
**Trigger:** cron-event (Gateway)

## Trading-Bot Snapshot

| Endpoint | Result | Latency |
|---|---|---|
| `/api/health` | 200 OK `{"service":"trading-bot-api","status":"ok"}` | 78ms ✅ |
| `/api/trades` | count:0, hasSession:true | 194ms ✅ |
| `/api/balance` | $773.35, hasSession:true | 255ms ✅ |
| `/api/metrics` | 1240 trades, -$529.25, WR 40.2%, PF 0.80 | 3055ms ⚠️ slow |
| `/api/closed-trades?days=1` | 0 trades | 192ms ✅ |
| `/api/closed-trades?days=7` | 43 trades (PF 0.48, -$92.15) | 336ms ✅ |

## Key Findings

- **Bot FLAT 67h+** seit letztem Real-Trade 24.06 15:14 UTC (AMZN +$15.55)
- **Balance unverändert:** $773.35 (DD -22.67%, 20% Auto-Stop fehlt)
- **Counter-Drift (3.5h):** tradeCount 1241→1240 (-1), profit -$518.18→-$529.25 (-$11.07), losingTrades 735→737 (+2), winningTrades 501→498 (-3)
  - **Aber:** closed-trades 1d = 0 → kein realer Trade!
  - **Erklärung:** capital.com counter-reaggregation (settlement/dedupe) — kein echter Verlust, Balance stimmt
- **7d-closed unverändert:** 43 trades, -$92.15 (rolling window nicht betroffen)
- **Money-Risk: 🟢 KEIN** (FLAT + Weekend)

## Action

- **HEARTBEAT_OK** — Standing Rule: Marvin 40+ Tage offline + So → kein User-Notify
- SESSION-STATE.md aktualisiert mit HB #3312 Snapshot

## Nächste Trigger

- Mo 29.06 14:30 UTC = US-Markt-Open (~28.5h)
- ⚠️ Auto-Stop HARD fehlt → wenn Bot Mo öffnet und DD >20% wird, kein Mechanismus stoppt
- **Prio #1 bei User-Return** weiterhin: Auto-Stop implementieren VOR Mo Open!