# HB #3859 / HB #0184 — 2026-07-21 18:43 UTC (Di 20:43 Berlin)

**Status:** STRONG_REPORT — 2 simultane L#56 Sizing-Bugs + 2 simultane L#40 Risk Re-Entries

## Live Data
- Balance: $11,527.69 (-$53.24 in 30min)
- All-time realized: +$1,049.92 (PF 1.10, WR 39.1%, 1,313T)
- 24h: 12 closed, +$176.86, PF 1.52, WR 58.3% (no new closes)
- 7d: not refreshed this HB
- Open: **8 positions** (vs 7 HB #0183)
- Floating: **-$75.73 RED** (vs -$43.07 HB #0183 = -$32.66 wider)
- Aggregate gross notional: ~494% balance
- Net exposure: ~213% balance

## Open Positions (8)
| Symbol | Dir | PnL | % | Notional% | Age | Alert |
|---|---|---|---|---|---|---|
| NVDA | BUY | +$43.25 | +2.86% | 66.0% | 3h53m | ✅ lone green |
| MSTR | BUY | -$13.77 | -0.70% | **85.7%** | 13min | 🚨 L#56+L#40 |
| AMD | SELL | -$38.73 | -1.90% | **88.4%** | 13min | 🚨 L#56+L#40 |
| BTCUSD | BUY | -$14.76 | -1.37% | 18.6% | 4h48m | safe |
| PLTR | BUY | -$4.01 | -0.23% | 75.1% | 58min | 🟡 borderline |
| META | SELL | -$25.71 | -2.17% | 51.5% | 5h03m | 🟡 |
| TSLA | BUY | -$12.08 | -0.62% | 83.9% | 37min | 🟡 high alloc |
| ETHUSD | BUY | -$9.92 | -0.71% | 24.0% | 1h43m | safe |

## Critical Patterns

### L#56 Double Sizing-Bug (NEW Peak since HB #3706)
- **MSTR 85.7%** (98.13 @ $100.83 = $9,893 notional) at L#56 threshold 75%
- **AMD 88.4%** (18.79 @ $542.45 = $10,193 notional) at L#56 threshold 75%
- Both opened within 40 sec (18:30:04 + 18:30:44) = batch entry pattern
- Previous HB #3706 worst: AMZN solo 97.4%. Now 2 simultaneous.

### L#40 Double Risk Re-Entry
- **MSTR**: SELL -$27.64 → closed → BUY -$13.77 fresh (direction flip in 30 min)
- **AMD**: -$146.78 SL close 16:38 → fresh SELL -$38.73 90min later (hostile asset revenge)
- MSTR had been losing -$27.64 before flip. AMD had been losing -$146.78 before close.

### L#48 SL Floor Risk
- AMD SELL 1.90% from entry. SL threshold likely -5%. Buffer 3.10%.
- MSTR BUY 0.70% from entry. SL threshold likely -5%. Buffer 4.30%.
- If MSTR drops -5% on $9,893 notional = -$494 realized loss.
- If AMD drops -5% on $10,193 notional = -$510 realized loss.
- Combined risk: -$1,000 if both SL fire.

## Swings vs HB #0183 (30 min)
- NVDA: +$24.85 → +$43.25 = **+$18.40** 🟢 (only gainer)
- BTC: -$14.22 → -$14.76 = -$0.54 (flat)
- ETH: -$9.64 → -$9.92 = -$0.28 (flat)
- META: -$23.69 → -$25.71 = -$2.02 (slight worse)
- TSLA: -$2.46 → -$12.08 = **-$9.62** 🔸 (fresh entry sliding)
- PLTR: +$9.73 → -$4.01 = **-$13.74** 🔸 (fresh re-entry sliding)
- MSTR: -$27.64 SELL → -$13.77 BUY = flip+re-entry

## Recommendation
⚠️ **PAUSE BOT via Dashboard** (https://tradingbot.marvinschwab.de)

Rationale:
1. 2 simultane L#56 sizing-bugs = unprecedented pattern since HB #3706
2. 2 simultane L#40 risk re-entries = bot revenge-trading hostile assets
3. Aggregate 494% gross exposure = highest in 24h
4. Live WR 12.5% = nearly all positions red
5. Combined MSTR+AMD SL risk = -$1,000 potential

## Action Options for Marvin
1. **Dashboard Pause** (preferred): https://tradingbot.marvinschwab.de — Pause-Button
2. **Capital.com direct**: Close MSTR BUY + AMD SELL manually (broker-side)
3. **Wait & monitor**: If neither SL fires in next 1h, exposure might mean-revert
4. **GitHub review**: Check `Marvin22222/tradingbot` repo for sizing logic / blacklist enforcement

## Lessons Reinforced
- L#40 (risk re-entry): confirmed pattern, bot does not learn from recent losses
- L#55 (blacklist ignored): AMD re-entered 90min after hostile SL
- L#56 (sizing-bug): MSTR 86% + AMD 89% simultaneous = bot does NOT enforce size limits
- L#68 (pause broken): not active since bot hasn't paused; risk building up

## Next HB
~19:13 UTC (Di 21:13 Berlin) = 30min cadence. Marvin likely still home.

Log: memory/2026-07-21.md (HB #0184) + heartbeat-state.json updated