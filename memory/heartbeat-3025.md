# Heartbeat #3025 — 2026-06-19 15:27 UTC

## Trading Bot Check

**API Health:** ✅ ok
**Balance:** $866.27 (stabil, unverändert seit #3020)
**Open Positions:** 0 (FLAT)
**FLAT Duration:** 28.93h (seit 2026-06-18 10:31:23Z, +28min seit #3024)
**Trades heute:** 0

## All-Time Metrics

| Metric | #3024 | #3025 | Delta |
|---|---|---|---|
| Total Trades | 1301 | **1305** | **+4** |
| Wins / Losses | 513W / 782L | 516W / 783L | +3W / +1L |
| Total PnL | -$709.84 | **-$695.68** | **+$14.16** |
| Win Rate | 39.4% | **39.5%** | +0.1pp |
| Profit Factor | 0.75 | **0.75** | = |

**Interpretation:** 4 neue AllTime-Trades via RECALC. 3W +1L. Netto +$14.16 (Avg ~$3.54/Trade). WR minimal besser. Pf bekannte Werte. Kein Handlungsbedarf.

## Status

- **HWM:** $1187.61 (unverändert seit #3023 RECALC)
- **DD%:** -27.06% (unverändert)
- **Max DD:** -29.07% (unverändert)
- **SSH Trigger:** 10/11 (stabil)
- **Auto-Stop:** CONDITION ERFUELLT → OBSERVE-MODE (Marvin 40+ Tage offline)
- **Bot Mode:** FLAT (kein Live-Risk, kein Live-Trading)

## Decision

**STEADY_STATE_FLAT_NO_NOTIFY** — Standing Rule: Marvin 40+ Tage offline → KEIN Telegram-Notify. Nichts hat sich geändert seit #3024 außer AllTime-RECALC. Bot ist FLAT → kein Live-Risk.

Nächster regulärer Heartbeat in ~30min.