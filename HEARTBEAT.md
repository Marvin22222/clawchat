# HEARTBEAT.md

## Last Update: Sun 2026-09-13 05:43 UTC (HB #5196)

## Current State
- **Balance:** $8,404.25 (-$0.34 vs #5195 $8,404.59 ⚠️ marginal drop) — /api/balance
- **Open positions:** 2
  - ETHUSD BUY pnl=-$7.25 entry=$2540.44 curr=$2522.795 size=0.454 (**+$1.33 ✅ IMPROVED vs #5195 -$8.58** — ETH bounced +$3.41 from $2,519.385 to $2,522.795)
  - BTCUSD SELL pnl=-$4.24 entry=$77091.35 curr=$77280.2 size=0.023 (**-$1.65 ⚠️ DETERIORATED vs #5195 -$2.59** — BTC rose ~$83 from $77,196.7 to $77,280.2, hurting short)
- **Live WR:** 0.0% UNCH (both red)
- **Unrealized PnL:** -$11.49 (-$0.32 vs #5195 -$11.17 ⚠️ NET WORSE — BTC bleeding > ETH recovery, same pattern as #5191)
- **Realized all-time:** 2084 trades / -$2,113.30 UNCH (per /api/overview)
- **Metrics drift:** 901 trades / -$1,700.71 (L#232 EXT, gap $412.59 UNCH)
- **closed2d:** 2 UNCH (no new closes since #5188; last close 2026-09-11T13:48:52 ETHUSD +€46.36)
- **Bot quiet:** ~39h54min (L#335 EXT, 49th+ occurrence)

## L#154 Status: ⚠️ 1/8 FIRED + L#386 FIRED UNCH ⚠️
1. ❌ Mass-close (~39h54min since last, 2026-09-11T13:48:52)
2. ❌ Protective exit
3. ❌ -8% SL fire (BTC -0.478%, ETH -1.257% — both far below)
4. ❌ API fail (7/7 healthy: health, balance, trades, metrics, overview, closed×2)
5. ❌ ±5% triggers (CG BTC +0.066%, CG ETH +0.468%, CG global -3.380%)
6. ✅ **L#154#6 CG buffer RECOVERED 1.620pp** (was 1.502pp #5195, **+0.118pp RECOVERED ✅**). 0.120pp cushion above 1.5pp L#352 warning line (was 0.002pp — **60× cushion ✅✅**). Still below 2.0pp safe zone. CG global -3.498% → -3.380% (+0.118pp improvement).
7. ⚠️ **L#154#7 BTC SELL >-$5 STILL UN-FIRED but BUFFER NARROWED** — was -$2.59 #5195, now -$4.24 (-$1.65 closer to trigger). **$0.76 buffer to -$5** (was $2.41 #5195). BTC needs $84 UP to $77,364 to fire trigger again. **First time buffer <$1.00 since BTC SELL position opened**.
8. ⚠️ **L#154#8 ETH SL STILL FIRED -$7.25** (was -$8.58 #5195, **+$1.33 IMPROVED ✅**). $2.25 past -$5 trigger. ETH $2,540.44 entry needs $17.645 UP for pnl > -$5 un-fire.
   - ⚠️ **L#386 ETH -$10 STILL FIRED -$7.25** (was -$8.58 #5195, **+$1.33 IMPROVED ✅**). $2.75 buffer (was $1.42 #5195 — **+$1.33 BUFFER EXPANDED ✅✅**). ETH bounce to $2,517.25 un-fires (currently $2,522.795 = $5.545 above).

## Watch for #5197 (~06:13 UTC Sun / 08:13 Berlin Sun-MORNING)
- ✅✅ **L#154#6 CG buffer RECOVERED 1.620pp** — moved AWAY from L#352 line. ETA to 2.0pp at current rate: ~3.2h.
- ⚠️ **L#154#7 BTC SELL buffer NARROWED $0.76** — closest to -$5 trigger since position opened. BTC $77,280.2 needs $84 UP to fire trigger.
- ⚠️ **L#154#8 ETH SL STILL FIRED -$7.25** — buffer $2.25 past. ETH $2,540.44 entry needs $17.645 UP for un-fire.
- ⚠️ **L#386 ETH -$10 STILL FIRED -$7.25** — buffer $2.75 (expanded $1.33 ✅). ETH $2,517.25 un-fires.
- 🟢🟡 **2 OPEN POSITIONS BOTH RED NET WORSE** — ETH long -$7.25 (improved $1.33 ✅), BTC short -$4.24 (worsened $1.65 ⚠️). Total unrealized -$11.49 (-$0.32 ⚠️).
- ⚫ **L#154#1 ETH >+5% UNFIRED** — CG ETH +0.468%, distance 4.532pp.
- ✅✅✅ **Kraken-CG spot divergences ULTRA-TIGHT <0.005pp** — BTC +0.0034%, ETH +0.0044%.
- ⚠️ **L#154#7 BUFFER ALERT** — at $0.76, watch closely. If BTC ticks up further, trigger may fire next cycle.
- 🤐 **Bot quiet 39h54min** post-mass-close (L#335 EXT, 49th+ occurrence).
- 🌅 **Marvin may be waking** (07:43 Berlin Sun-MORNING, weekend sleep-in). Morning digest ready.
- 🔔 **Notify-Blackout L#262/L#66 EXT** ACTIVE — Telegram broken 30d+, silent-log only.

## Market Context
- Kraken BTC $77,281.60 (+0.023% GREEN, sign-flipped from RED #5193)
- Kraken ETH $2,522.77 (-0.106% RED)
- CG BTC $77,279 (+0.066% GREEN, sign-flipped)
- CG ETH $2,522.66 (+0.468% GREEN)
- CG global mc_24h_usd -3.380% (was -3.498% #5195, **+0.118pp IMPROVED**)
- CG buffer 1.620pp (was 1.502pp #5195, **+0.118pp RECOVERED**)
- CG vol 24h $45.35B / BTC dom 58.732% / ETH dom 11.652% / 21,164 active
- Bot vs Kraken Ticker: BTC -$1.40/-0.0018% ✅✅✅ / ETH +$0.025/+0.0001% ✅✅✅ PERFECT
