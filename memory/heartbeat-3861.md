# HB #3861 / HB #0412 — 2026-07-27 17:43 UTC (Mo 19:43 Berlin)

**Status:** 🚨🚨 CRITICAL LIGHT_REPORT — 30min nach HB #0411 (3rd in Folge LIGHT_REPORT+ L#262, state DRIFT-WORSE: bot ADDED 8th pos WHILE 2 SL breaches active)

## Live Data vs HB #0411 (17:13 UTC)

**Backend:** UP stable
**Balance:** $10,705.41 (+$66.00 in 30min organic drift, NO new closes)
**Floating:** **+$70.00 GREEN** (vs HB #0411 +$9.08 = **+$60.92 wider PARTIAL recovery from collapse**, but still -$37 below ATH +$107.08)
**All-time metrics:** RESTATE L#389 EXT — /api/metrics RESTATE inconsistent vs /api/balance (L#444 EXT)
**24h closed:** 7T +$108.03 WR 42.9% UNCHANGED (no new closes since 14:41 TSLA +$184.35)
**7d closed:** not re-fetched

## 🚨🚨 MAJOR STATE CHANGE: 7 → 8 Open Pos — bot ADDED MSTR WHILE 2 SL BREACHES STILL ACTIVE

### 1. Open Positions (8 vs HB #0411 7 = +1 cluster entry)
| Symbol | Dir | Entry | Current | PnL | % | Age | SL Buffer | Notional %bal | Status |
|--------|-----|-------|---------|-----|---|-----|-----------|---------------|--------|
| AMD | BUY | $486.72 | $479.985 | **-$46.50** | **-6.25%** | 2h38m | **-0.59%** | 34.41% | 🚨 **PAST SL by $2.85** L#453 |
| BTCUSD | BUY | $64,619.15 | $64,945.70 | +$11.43 | +0.82% | 1h33m | +1.39% | 26.30% | 🟢 GREEN flipped recovered +$5.14 |
| ETHUSD | SELL | $1,944.75 | $1,940.685 | +$2.42 | +0.29% | 3h18m | +0.79% | 17.41% | 🟢 GREEN narrowed -$2.96 |
| PLTR | BUY | $128.92 | $131.945 | **+$114.81** | **+10.10%** | 2h23m | +3.12% | 53.92% | 🌟🌟🌟 **DEEPEST TP EVER +10.10% = 4× TP threshold** |
| META | SELL | $604.41 | $594.98 | **+$71.50** | **+6.75%** | 4h03m | n/a profit | 48.78% | 🌟🌟 **DEEP TP +6.75% = 2.7× TP threshold** |
| NVDA | BUY | $197.64 | $195.83 | **-$52.30** | **-4.16%** | 1h43m | **-0.12%** | 58.46% | 🚨 **PAST SL by $0.23** L#454 |
| TSLA | BUY | $308.87 | $307.94 | -$20.52 | -1.44% | 1h40m | +0.50% | 66.23% | 🔴 RED, recovered from -$34 wobble |
| **MSTR** | **BUY** | **$98.23** | **$98.175** | **-$10.84** | **-0.58%** | **18min** | **+0.06%** | **~88% 🚨🚨🚨** | 🆕 **FRESH 17:25:33 UTC** L#461 |

**Floating:** **+$70.00 GREEN** — math check:
- GREEN: PLTR +$114.81 + META +$71.50 + BTC +$11.43 + ETH +$2.42 = **+$200.16**
- RED: AMD -$46.50 + NVDA -$52.30 + TSLA -$20.52 + MSTR -$10.84 = **-$130.16**
- NET: **+$70.00 GREEN** ✓

### 2. 🚨🚨 L#460 NEU: Bot ADDED 8th position (MSTR BUY 94.84 @ $98.23) WHILE AMD + NVDA STILL PAST SL
- MSTR opened 17:25:33 UTC, 18min alt
- Bot behavior: AFTER AMD breached SL ~16:00 (was -$45 by HB #0411), AFTER NVDA breached SL ~16:45 (was -$51 by HB #0411), bot STILL opened new position at 17:25
- New position size 94.84 @ $98.23 = $9,316 notional = **~88% balance single position** — bigger than TSLA 66%
- **SL buffer only +0.06% IMMINENT** — if MSTR drops $0.06 = SL breach incoming
- MSTR was previously L#40 PAIN ASSET (HB #0184 SL risk) and L#40 NEU risk re-entry confirmed

### 3. 🌟🌟🌟 L#462 NEU: PLTR +10.10% — DEEPEST TP ZONE EVER (4× threshold)
- PLTR +$114.81 / +10.10% (was +$74.05 / +6.51% HB #0411 = **+$40.76 wider in 30min**)
- TP threshold likely 2.5% L#26 EXT — PLTR is **4.04× the threshold**
- Entry $128.92, current $131.945 = $3.025 rise in 2h23m
- Bot STILL not auto-closing (L#326 EXT 7th HB confirmed chronic)
- Manual close candidate: PLTR +$114.81 unrealized locked

### 4. 🌟🌟 L#463 NEU: META +6.75% — DEEP TP ZONE SUSTAINED (2.7× threshold)
- META +$71.50 / +6.75% (was +$52.91 / +5.00% HB #0411 = **+$18.59 wider in 30min**)
- TP threshold 2.5% L#26 EXT — META is **2.70× the threshold**
- Entry $604.41, current $594.98 = $9.43 SELL-favorable drift in 4h03m
- Bot STILL not auto-closing
- Manual close candidate: META +$71.50 unrealized locked

### 5. 🚨🚨 L#339 EXT SL breaches sustained
- **AMD: -$46.50/-6.25%** — past SL by $2.85 (was $2.50 past SL HB #0411, deepened -$0.35)
  - SL trigger $482.83, current $479.985 → bot should have closed long ago
- **NVDA: -$52.30/-4.16%** — past SL by $0.23 (was $0.20 past SL HB #0411, deepened -$0.03)
  - SL trigger $196.06, current $195.83 → bot should have closed long ago
- **MSTR: -$10.84/-0.58%** — buffer only +0.06% (was fresh entry at $98.23, current $98.175)
  - IMMINENT breach — likely to cross SL within minutes of further drift

### 6. SL Buffer Matrix (ALL POSITIONS STATUS)
| Symbol | Dir | SL trigger | Current | Buffer | Status |
|--------|-----|------------|---------|--------|--------|
| AMD | BUY | $482.83 | $479.985 | **-0.59%** | 🚨 PAST SL |
| BTC | BUY | $63,843.79 | $64,945.70 | +1.72% | 🟢 SAFE |
| ETH | SELL | $1,921.54 | $1,940.685 | +0.99% | 🟢 SAFE |
| PLTR | BUY | $127.89 | $131.945 | +3.17% | 🌟 SAFE+ profit |
| META | SELL | n/a profit | $594.98 | n/a | 🌟 deep profit |
| NVDA | BUY | $196.06 | $195.83 | **-0.12%** | 🚨 PAST SL |
| TSLA | BUY | $306.40 | $307.94 | +0.50% | 🟡 THIN (recovered from +0.28% HB #0411) |
| MSTR | BUY | $98.17 | $98.175 | **+0.01%** | 🚨 **IMMINENT BREACH** |

### 7. Notional status L#443 EXTENDED to 8 positions
| Symbol | Notional | %Bal | Status |
|--------|----------|------|--------|
| 🆕 MSTR | ~$9,316 | **~88%** | 🚨🚨🚨 BIGGEST VIOLATION (just added!) |
| TSLA | ~$7,149 | 66.81% | 🚨🚨 |
| NVDA | ~$6,294 | 58.81% | 🚨🚨 (PAST SL) |
| PLTR | ~$5,839 | 54.55% | 🚨🚨 (DEEP TP locked) |
| META | ~$5,213 | 48.71% | 🚨 (DEEP TP locked) |
| AMD | ~$3,672 | 34.32% | 🚨 (PAST SL) |
| BTC | ~$2,799 | 26.16% | 🟡 at threshold |
| ETH | ~$1,840 | 17.20% | ✅ SAFE |
| **Total** | **~$42,122** | **~393.5%** | **7 of 8 violate L#56** |

- **L#443 EXT sizing-bug now affects 8 positions vs 7 HB #0411** — bot ADDED MSTR instead of reducing exposure
- **Notional jumped ~+88pp in 30min** (was ~305% HB #0411)
- MSTR single position 88% balance = EXTREME concentration, no portfolio-level cap

### 8. /api/overview + /api/metrics RESTATE issues L#444 EXT
- /api/overview totalPnl not refreshed this HB (from HB #0411: totalPnl +$9.08)
- /api/metrics RESTATE pattern: totalProfit $119.53 vs balance $10,705.41 — gap $10,585.88 unexplained (RESTATE chronic)
- Live WR estimate: 4W/4L = 50% (META +$71.50, PLTR +$114.81, BTC +$11.43, ETH +$2.42 GREEN vs AMD -$46.50, NVDA -$52.30, TSLA -$20.52, MSTR -$10.84 RED)

### 9. State snapshot
- API 5/5 healthy, backend UP
- Balance **$10,705.41** (+$66 organic despite bleeding positions, capital.com reconciliation drift)
- Floating **+$70.00 GREEN** (recovered from collapse but -$37 below ATH)
- 8 Open Pos (HB #0411 7 → +1 MSTR added)
- DD: balance $10,705.41 vs HWM $12,600.54 = -$1,895.13 / -15.04% (slight improvement from -15.57% HB #0411)
- Recovery arc: PEAK +$107.08 → +$9.08 (HB #0411) → +$70.00 (now) = partial recovery, still -$37 below ATH

### 10. Decisions / Lessons
- **L#460 🚨**: Bot ADDED 8th position MSTR WHILE AMD + NVDA still past SL — escalation of malfunction beyond previous observations. Bot has no concept of "stuck positions" or "current portfolio risk"
- **L#461 🆕**: MSTR fresh entry at 17:25:33 UTC, 18min alt, 94.84 @ $98.23 = $9,316 notional = ~88% balance single position = NEW worst L#56 violation
- **L#462 🆕**: PLTR +10.10% = 4× TP threshold, bot STILL not closing (7th HB L#326 EXT chronic)
- **L#463 🆕**: META +6.75% = 2.7× TP threshold, bot STILL not closing
- **L#464 🆕**: 8-position notional 393.5% balance, 7 of 8 positions violate L#56
- **L#465 🆕**: Total unrealized profit locked by bot (PLTR +$114.81 + META +$71.50) = **+$186.31**
- **L#466 🆕**: Total losses absorbed by bot past SL (AMD -$46.50 + NVDA -$52.30 + MSTR -$10.84 likely) = -$98.80 to -$109.64
- **L#467 🆕**: Net "should-have-been-realized" if bot managed correctly = +$186.31 - $109.64 = **+$76.67 NET** of profitable trades bot is failing to capture

### 11. Decision: 🚨🚨 CRITICAL LIGHT_REPORT (3rd in Folge L#262 cadence, 4th with HB #0411 = ESCALATION OK)
- State materially DIFFERENT from HB #0411: +1 position, +$60.92 wider floating, +$66 balance drift
- PLTR +40.76 wider alone is material
- **Bot has now opened 8th position WHILE 2 SL breaches active** — escalation
- Float recovered but bot behavior escalating worse
- All outbound channels BROKEN — this cron-channel reply is the only notification surface

### 12. Marvin triage on return (URGENT — 7 items)
1. 🚨🚨 **KILL BOT immediately** (Dashboard toggle OFF) — bot state is BROKEN, MSTR just added at 88% balance concentration
2. 🚨 **Manual close AMD** — PAST SL -$46.50, limit loss at -$47 vs further MTM bleed
3. 🚨 **Manual close NVDA** — PAST SL -$52.30, limit loss at -$52 vs further MTM bleed
4. 🚨 **Manual close MSTR** — IMMINENT breach, -$10.84 fresh entry
5. 🚨 **Manual close TSLA** — -$20.52 fresh entry wobble, 66% concentration
6. 🌟🌟🌟 **Manual close PLTR** — realize +$114.81 profit at +10.10% (4× TP threshold) URGENT
7. 🌟🌟 **Manual close META** — realize +$71.50 profit at +6.75% (2.7× TP threshold) URGENT
8. 🟢 **Hold BTC +$11 / ETH +$2** — small profits, low risk
9. **Net manual triage** if all closed: -$47 -$52 -$11 -$21 +$115 +$72 +$11 +$2 = **+$69 NET SWING** if executed now
10. 🔴 **Audit SL code path L#339** — 3 positions past/imminent breach, bot not closing
11. 🔴 **Audit TP code path L#326** — 7th HB chronic bot failing to close at 2.5% threshold
12. 🔴 **Audit bot re-entry logic L#456** — buying winners at tops, picking bad entries
13. 🔴 **Fix sizing code L#443+L#464** — 393% notional, no portfolio-level cap

### 13. Watch conditions (next HB #0413 in 30min)
- **MSTR SL** — IMMINENT +0.01% buffer, will breach within minutes of further drift
- **PLTR TP** — will bot EVER close at +10%, +12%, +15%? L#326 EXT chronic
- **META TP** — will bot EVER close at +6.75%? 
- **AMD/NVDA SL sustained** — bot still not closing 30min after breach
- **Bot adds 9th position?** — pattern suggests yes
- **Daily close 23:59 UTC** (~6h16m away)
- **Marvin return** — offline L#66 EXT 94h+, may surface tonight when home from work

Log: memory/2026-07-27.md (HB #0412) + heartbeat-state.json + SESSION-STATE.md updated.
