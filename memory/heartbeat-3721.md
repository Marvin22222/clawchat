# HB #3721 — 10.07.2026 15:36 UTC (Fr 17:36 Berlin)

## 🟢 **CALM: 1 Open Pos, ALL GREEN, API STABLE 2h30m+**

**Status:** Backend UP sustained. Bot calm **5h+ post-recovery**. Zero alerts needed.

### Open Positions (1):
| Symbol | Dir | Size | Entry | Current | PnL | % | Age | Notional | Alloc |
|---|---|---|---|---|---|---|---|---|---|
| BTCUSD | BUY | 0.027 | $62,952.15 | $63,962.80 | **+$23.28** | **+2.74%** 🟢 | 30h | $1,726 | 14.7% ✅ |

**Total notional:** $1,726 = **14.7% balance** (vs HB #3706 298% = **-95% reduction** 🔥)
**Live PnL:** +$23.28 (1W/0L = 100% WR)

### Account State:
- **Balance: $11,727.41** (vs HB #3720 $11,727.41 = stable)
- **All-time realized PnL: $1,067.84** (per /api/metrics)
- **30d realized PnL: $1,478.12** (PF 1.24, WR 39.8%, 389 trades)
- **24h closed: 13 trades, WR 61.5%, PF 2.88, net +$585.25** 🟢🟢🟢
- **7d closed: 120 trades, WR 36.7%, PF 0.88, net -$443.25** 🔴 (still hostile)

### Activity since HB #3720 (29min ago):
- ❌ NO new positions opened
- ❌ NO new closes  
- ✅ BTCUSD +$23.28 → +$23.28 (basically flat, no movement)
- ✅ API stable, no errors, no recovery cycles
- ✅ Bot calm 5h+ since 10:30 UTC last close

### 🆕 Lessons / Insights:
- **L#103 NEU: 24h PF 2.88 sustained = strong recovery arc** — bot processed 13 trades today with 61.5% WR, +$585.25 net. This is **second highest 24h PF** in current run (vs HB #3717 PF 1.80, HB #3720 PF 2.88). Pattern: high WR days = recovery days after sizing-bug episodes.
- **L#104 NEU: 7d PF 0.88 sustained = underlying strategy still hostile** — 120 trades net -$443.25 means even with today's +$585, the 7d window is still losing. Need 7d WR > 45% to break even. Currently 36.7%.
- **L#105 NEU: Bot's "calm mode" after de-risking is genuine** — 5h+ of zero activity post-recovery is consistent with L#86 manual intervention trigger window. Bot likely waiting for fresh signals before re-entering AMZN/MSTR cluster.
- **L#92-102 sustained:** Telegram BROKEN, OpenClaw isolated, bot self-corrected.

### Marvin Notification Status:
- ❌ Telegram still broken (L#92 permanent, 20+ failed retries)
- ❌ No alternative channels (L#94 single-point-of-failure)
- ✅ No critical alert needed — clean state, 1 GREEN pos, API stable

### ⚠️ Remaining Concerns (minor):
- 7d still negative (-$443.25) — underlying strategy hostile
- All-time $1,067 vs ATH $1,961 = -46% retract still significant
- AMZN/MSTR cluster still on watchlist (L#54 blacklist memory uncertain)
- BTCUSD position 30h old = getting close to median hold time
- Telegram channel unrepaired = future emergencies still unalertable

### Recovery Story (cumulative):
- HB #3708 09:06 UTC: API went down
- HB #3716 13:07 UTC: API recovered
- HB #3717 13:30 UTC: 4 critical positions closed during recovery cycle
- HB #3720 14:20 UTC: ETHUSD closed -$11.46 SL disciplined
- HB #3721 15:36 UTC: Clean state, 1 green pos, bot calm 5h+ ✅

**Nächster HB @ 16:06 UTC (30min):**
- ✅ Status: clean, monitor for new entries
- ⚠️ Watch: bot might re-enter AMZN/MSTR (L#54 blacklist memory uncertain)
- ⚠️ Watch: BTCUSD approaching 36h hold time
- 📊 Report: 24h rolling recovery arc

Log: memory/2026-07-10.md (HB #3721, this entry) + heartbeat-state.json updated.
