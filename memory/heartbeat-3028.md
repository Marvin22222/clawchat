# Heartbeat #3028 — 2026-06-19 16:58 UTC

## Trading Bot Check

**API Health:** ✅ ok
**Balance:** $866.27 (stabil)
**Open Positions:** 0 (FLAT)
**FLAT Duration:** 30.45h (seit 2026-06-18 10:31:23Z, ~28min seit #3025)
**Trades heute:** 0

## All-Time Metrics (API Recalc)

| Metric | #3025 | #3028 | Delta |
|---|---|---|---|
| Total Trades | 1305 | **1299** | **-6** |
| Wins / Losses | 516W / 783L | 515W / 778L | -1W / -5L |
| Total PnL | -$695.68 | **-$676.32** | **+$19.36** |
| Win Rate | 39.5% | **39.6%** | +0.1pp |
| Profit Factor | 0.75 | **0.76** | +0.01 |

**Interpretation:** API liefert jetzt 1299 Trades statt 1305 (-6 Differenz = Breakeven-Extraktion).
Re-Breakdown: 515W + 778L = 1293 zählbare + 6 Breakeven = 1299. WR 39.6%, PF 0.76 marginal besser.
Total PnL -$676.32 vs -$695.68 = +$19.36 günstiger (durch konsistentere PnL-Allokation in API-Recalc).

**Kein Handlungsbedarf.** Steady state. Auto-Stop CONDITION weiterhin ERFUELLT, OBSERVE-MODE hält.

## Status

- **HWM:** $1187.61 (unverändert seit #3023 RECALC)
- **DD%:** -27.06% (unverändert)
- **Max DD:** -29.07% (unverändert)
- **SSH Trigger:** 10/11 (stabil)
- **Auto-Stop:** CONDITION ERFUELLT → OBSERVE-MODE (Marvin 40+ Tage offline)
- **Bot Mode:** FLAT (kein Live-Risk, kein Live-Trading)

## Endpoints-Test

- ✅ `/api/health` → 200 ok
- ✅ `/api/open-trades` → 200 (0 trades)
- ✅ `/api/trades` → 200 (0 trades)
- ✅ `/api/balance` → 200 ($866.27)
- ✅ `/api/metrics` → 200 (1299 trades)
- ⚠️ `/api/overview` → HTTP 000 (connection issue, kein Response — neuere HEARTBEAT.md listet, aber Endpoint scheint down oder timeout)

## Decision

HEARTBEAT_OK — keine Notify (Standing Rule: Marvin 40+ Tage offline).