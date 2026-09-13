# SESSION-STATE.md - HOT RAM (WAL Protocol)

**Last Update:** Sun 2026-09-13 05:43 UTC (HB #5196 — RECONCILED vs #5195 04:43)
**Status:** ⚠️ **1/8 L#154 TRIGGERS FIRED + L#386 FIRED ⚠️** (UNCH from #5195). L#154#8 ETH SL STILL FIRED (-$7.25, **+$1.33 IMPROVED ✅**). L#386 ETH -$10 STILL FIRED (-$7.25, **+$1.33 IMPROVED ✅ — buffer EXPANDED $1.42 → $2.75 ✅✅**). L#154#6 CG buffer RECOVERED +0.118pp to 1.620pp ✅✅ (moved AWAY from L#352 line). **L#154#7 BTC SELL BUFFER NARROWED to $0.76** (was $2.41 #5195) — closest to trigger since position opened.

## Quick Context
- **Time:** Sun 2026-09-13 05:43 UTC = 07:43 Berlin (Sun-EARLY-MORNING, NOTIFY-BLACKOUT ✅)
- **Mode:** Cron-event heartbeat (silent-log L#262/L#66 EXT, Telegram broken 30d+)
- **User:** Marvin Schwab (in Beziehung, Albstadt-Alzenau, Bayern) — likely asleep Sun-EARLY-MORNING / weekend sleep-in / may be waking
- **Trading bot:** Running on IONOS VPS (8GB RAM, Docker)
  - URL: https://tradingbot.marvinschwab.de
  - GitHub: Marvin22222/tradingbot (branch: dev, HEAD a51e05f5e12241aaccdac4cba60b602a00401733, ~65h no commits)

## Current State (HB #5196 RECONCILED vs #5195 04:43)
- **Balance:** $8,404.25 (-$0.34 vs #5195 $8,404.59 ⚠️)
- **Open positions:** 2 (ETHUSD BUY -$7.25 ✅, BTCUSD SELL -$4.24 ⚠️) — BOTH RED ⚠️ (ETH IMPROVED +$1.33, BTC DETERIORATED -$1.65, NET -$0.32 ⚠️)
- **Unrealized PnL:** -$11.49 (-$0.32 vs #5195 -$11.17 ⚠️ NET WORSE — BTC bleeding > ETH recovery)
- **Live WR:** 0.0% UNCH (both positions RED)
- **Realized all-time (overview):** 2084 trades / -$2,113.30 UNCH
- **Realized all-time (metrics, L#232 EXT):** 901 trades / -$1,700.71 UNCH, counter drift gap $412.59 UNCH
- **1/8 L#154 triggers FIRED + L#386 FIRED ⚠️** (UNCH from #5195)

## Position Detail (HB #5196 vs #5195)
- ✅🟡 **ETHUSD BUY:** -$7.25 / -1.257% margin (was -$8.58 #5195, **+$1.33 IMPROVED ✅**)
  - entry $2,540.44, current bot $2,522.795 (was $2,519.385 #5195)
  - **L#154#8 ETH SL STILL FIRED** — $2.25 past -$5 trigger (was $3.58 #5195, **-$1.33 IMPROVED ✅**).
  - **L#386 ETH -$10 STILL FIRED** — $2.75 buffer (was $1.42 #5195, **+$1.33 EXPANDED ✅✅**). ETH bounce to $2,517.25 un-fires (currently $2,522.795 = $5.545 above).
- ⚠️🟡 **BTCUSD SELL:** -$4.24 / -0.478% margin (was -$2.59 #5195, **-$1.65 DETERIORATED ⚠️**)
  - entry $77,091.35, current bot $77,280.2 (BTC rose ~$83 from $77,196.7 #5195, hurting short)
  - **L#154#7 BTC SELL >-$5 STILL UN-FIRED ⚠️** — $0.76 buffer to -$5 trigger (was $2.41 #5195, **-$1.65 NARROWED ⚠️**). BTC needs $84 UP to $77,364 to fire trigger. **First time buffer <$1.00 since position opened**.

## L#154 Trigger Status: ⚠️ 1/8 FIRED + L#386 FIRED ⚠️ (UNCH from #5195)
1. ❌ Mass-close (none since 2026-09-11T13:48:52, ~39h54min ago)
2. ❌ Protective exit
3. ❌ SL fire (-8% PnL) (BTC -0.478%, ETH -1.257% — far below -8%)
4. ❌ API fail (7/7 healthy)
5. ❌ ±5% (CG BTC +0.066% GREEN, CG ETH +0.468% GREEN, CG global -3.380% — none near ±5%)
6. ✅✅ **L#154#6 CG buffer RECOVERED 1.620pp** (was 1.502pp #5195, **+0.118pp RECOVERED ✅✅**). 0.120pp cushion above 1.5pp L#352 warning (60× cushion expansion from 0.002pp #5195). Still below 2.0pp safe zone but moving AWAY from warning.
7. ⚠️ **L#154#7 BTC SELL >-$5 STILL UN-FIRED but BUFFER NARROWED** (was $2.41 #5195, now $0.76 ⚠️). BTC needs $84 UP to fire trigger. **CLOSEST TO TRIGGER since position opened**.
8. ✅⚠️ **L#154#8 ETH SL STILL FIRED -$7.25** (was -$8.58 #5195, **+$1.33 IMPROVED ✅**). $2.25 past -$5 trigger (was $3.58 #5195).
   - ⚠️ **L#386 ETH -$10 STILL FIRED -$7.25** (was -$8.58 #5195, **+$1.33 IMPROVED ✅**). $2.75 buffer (was $1.42 #5195 — **+$1.33 BUFFER EXPANDED ✅✅**).

## Market Snapshot
- **Kraken BTC:** Ticker c=$77,281.60 (+0.023% GREEN, sign-flipped from -0.082% RED #5193), Ticker o=$77,264.20. 24h hi $77,490 UNCH, lo $77,050 UNCH (held 9+ hours).
- **Kraken ETH:** Ticker c=$2,522.77 (-0.106% RED). Ticker o=$2,525.44. 24h hi $2,545 UNCH, lo $2,508.54 UNCH (held 9+ hours).
- **CG BTC:** $77,279 / **+0.066% GREEN 24h** (was -0.051% RED #5193, sign-flipped ✅). +0.117pp improvement.
- **CG ETH:** $2,522.66 / **+0.468% GREEN 24h** (was +0.314% #5193, +0.154pp UP ✅).
- **CG global:** -3.380% RED 24h (was -3.498% #5195, **+0.118pp IMPROVED ✅✅**).
- **CG buffer to -5% trigger:** **1.620pp** (was 1.502pp #5195, **+0.118pp RECOVERED ✅✅**). 0.120pp cushion above 1.5pp L#352 warning (was 0.002pp — **60× expansion ✅✅**). Still below 2.0pp safe zone.
- **CG vol 24h:** $45.35B (vs #5195 $46.58B, -$1.23B ⚠️).
- **CG active cryptos:** 21,164 (+6 vs #5195 21,158).
- **CG BTC dom:** 58.732% / **ETH dom:** 11.652%.
- **Kraken-CG spot divergence BTC:** +$2.60 / +0.0034% ✅✅✅ ULTRA-TIGHT.
- **Kraken-CG spot divergence ETH:** +$0.11 / +0.0044% ✅✅✅ ULTRA-TIGHT.
- **Kraken-CG chg divergence BTC:** 0.043pp ✅✅ TIGHT.
- **Kraken-CG chg divergence ETH:** 0.574pp ⚠️ (Kraken -0.106% vs CG +0.468%, sign-flip window artifact).

## Closed-Trades Window Rolls
- **days=1:** count 0 UNCH (L#388 stale window artifact — known issue, use days=2).
- **days=2:** count 2 UNCH. Trades UNCH: ETH +€46.36, BTC -€4.70.
- L#348 EXT validated as expected rolling window behavior.

## Cross-refs ✅✅✅ BOT FULLY RECONCILED (ULTRA-TIGHT, L#355 EXT)
- BTC bot $77,280.2 vs Kraken Ticker c=$77,281.60 = -$1.40 / -0.0018% ✅✅✅ ALIGNED.
- ETH bot $2,522.795 vs Kraken Ticker c=$2,522.77 = +$0.025 / **+0.0001% PERFECT ✅✅✅** (best ETH alignment since position opened).
- BTC bot vs CG $77,279 = +$1.20 / +0.0016% ✅✅.
- ETH bot vs CG $2,522.66 = +$0.135 / +0.0054% ✅✅.

## Watch for next HB (#5197 ~06:13 UTC Sun / 08:13 Berlin Sun-MORNING)
- ✅✅ **L#154#6 CG buffer RECOVERED 1.620pp** — moved AWAY from L#352 line. ETA to 2.0pp at current rate: ~3.2h if rate holds.
- ⚠️ **L#154#7 BTC SELL buffer $0.76** — closest to -$5 trigger. BTC $77,280.2 needs $84 UP to fire trigger.
- ⚠️ **L#154#8 ETH SL STILL FIRED** — $2.25 past. ETH $2,522.795 needs $17.645 UP to $2,540.44 entry for un-fire.
- ⚠️ **L#386 ETH -$10 STILL FIRED** — buffer $2.75 (expanded $1.33 ✅). ETH bounce to $2,517.25 un-fires (currently $2,522.795 = $5.545 above).
- 🟢🟡 **2 OPEN POSITIONS BOTH RED NET WORSE** — ETH long -$7.25 (improved $1.33 ✅), BTC short -$4.24 (worsened $1.65 ⚠️). Total unrealized -$11.49 (-$0.32 ⚠️).
- ⚫ **L#154#1 ETH >+5% UNFIRED** — CG ETH +0.468%, distance 4.532pp.
- ✅✅✅ **Kraken-CG spot divergences ULTRA-TIGHT <0.005pp** — BTC +0.0034%, ETH +0.0044%.
- ⚠️ **L#154#7 BUFFER ALERT** — at $0.76, watch closely. If BTC ticks up further, trigger may fire next cycle.
- 🤐 **Bot quiet 39h54min** post-mass-close (L#335 EXT, 49th+ occurrence).
- 🌅 **Marvin may be waking** (07:43 Berlin Sun-MORNING, weekend sleep-in).
- 🔔 **Notify-Blackout L#262/L#66 EXT** ACTIVE — Telegram broken 30d+, silent-log only. CG buffer recovered, but still cannot notify even if L#352 fired.

## Notification Blackout
- L#262 / L#66 EXT — Telegram broken 30d+, no notifications sent. Silent-log every HB.

## Lessons active
- **L#413 NEW**: ✅✅ **CG buffer RECOVERED +0.118pp** (1.502pp #5195 → 1.620pp #5196). CG global -3.498% → -3.380%. Cushion expanded 60× from 0.002pp to 0.120pp above L#352 line. BTC sign-flipped on Kraken (-0.082% RED → +0.023% GREEN). Recovery burst L#349 EXT continued for 4th cycle.
- **L#414 NEW**: ⚠️ **L#154#7 BTC SELL buffer NARROWED to $0.76** — was $2.41 #5195, now -$4.24 (-$1.65 closer to trigger). BTC rose ~$83 in 1h. First time buffer <$1.00 since position opened.
- **L#415 NEW**: ✅✅ **L#386 ETH -$10 buffer EXPANDED to $2.75** — was $1.42 #5195, now +$1.33 improvement. ETH bounced $3.41. Buffer expansion pattern: $1.42 → $2.75 in 1h. ETH trending toward un-fire ($2,517.25 ETH price = $5.545 away).
- **L#154#6 EXT**: ✅✅ **CG buffer RECOVERED +0.118pp** (1.502pp → 1.620pp). Still below 2.0pp safe zone but moved AWAY from L#352 line. Recovery burst L#331 EXTENDED. ETA to 2.0pp at +0.118pp/h rate: ~3.2h ≈ 08:55 UTC Sun if rate holds.
- **L#154#7 EXT**: ⚠️ **BTC SELL STILL UN-FIRED but BUFFER NARROWED ⚠️** (was $2.41 #5195, now $0.76). BTC needs $84 UP to $77,364 to fire trigger. Position approaching re-fire threshold for 3rd time in cycle.
- **L#154#8 EXT**: ⚠️ ETH SL STILL FIRED -$7.25 (was -$8.58 #5195, **+$1.33 IMPROVED ✅**). $2.25 past -$5 trigger (was $3.58). ETH $2,540.44 entry needs $17.645 UP; $2,529.43 for pnl > -$5 un-fire buffer.
- **L#386 EXT**: ⚠️ ETH -$10 PnL STILL FIRED -$7.25 (was -$8.58 #5195, **+$1.33 IMPROVED ✅**). $2.75 buffer (was $1.42). ETH bounce to $2,517.25 un-fires (currently $2,522.795 = $5.545 above). **Buffer expansion trend healthy**.
- **L#352 EXT**: ⚠️ CG buffer 1.620pp — 0.120pp cushion above 1.5pp warning line (was 0.002pp — 60× expansion). NOT in warning zone now. May dip back below in next HB but trending UP.
- **L#336 EXT**: ⚠️ **CG buffer CROSSED BELOW 2.0pp safe zone** — 1.620pp now. Sequence: 0.795pp → 3.130pp → 3.278pp → 3.265pp → 2.88pp → 2.887pp → 2.713pp → 2.786pp → 2.839pp → 2.461pp → 1.501pp → 1.502pp → **1.620pp**. Buffer oscillating in 1.5-2.0pp zone.
- **L#355 EXT**: ✅✅✅ **Bot ULTRA-TIGHT reconciliation sustained** — BTC bot $77,280.2 vs Kraken Ticker c=$77,281.60 = -$1.40 / -0.0018%. ETH bot $2,522.795 vs Kraken Ticker c=$2,522.77 = +$0.025 / **+0.0001% PERFECT ✅✅✅** (best ETH alignment since position opened).
- **L#246 EXT**: ✅✅✅ **Kraken-CG spot divergences ULTRA-TIGHT sustained** — BTC +0.0034%, ETH +0.0044% (both <0.005pp). L#246 fully de-escalated for both assets on spot basis. ETH chg divergence widened to 0.574pp (sign-flip window artifact, L#388).
- **L#232 EXT**: ⚠️ Counter drift gap UNCH $412.59 — overview realizedPnl -$2,113.30, metrics totalProfit -$1,700.71. /metrics totalTrades 901 UNCH.
- **L#335 EXT**: 🤐 Bot quiet 39h54min since 2026-09-11T13:48:52 mass-close (49th+ occurrence). Defensive posture holding.

## Memory State
- Today's file: /home/node/.openclaw/workspace/memory/2026-09-13.md (appending HB #5196, now 290+ lines)
- Yesterday: /home/node/.openclaw/workspace/memory/2026-09-12.md
- HEARTBEAT.md: updated for #5196
- heartbeat-state.json: updated for #5196
