# HB #3796 — 12.07.2026 22:36 UTC (Mo 00:36 Berlin) — 🤐 HEARTBEAT_OK SILENT: FRESH BTC SHORT +$37 GREEN, ETH CLOSED +$9, NET FLAT NEAR ZERO, MITTERNACHT REACHED

**API Status (22:36 UTC):**
- /api/health: 200 ✅
- /api/trades: 200, **1 OPEN POS** (BTC SELL — ETH closed 30min ago)
- /api/balance: $11,479.96 (vs $11,461.57 HB #3795 21:37 = +$18.39 = +0.16% in 1h, noise + tiny realized)
- /api/metrics: 1,375 trades PF 1.09 WR 39.3% totalProfit $813.37 (stable, slight uptick vs 07:06)

**Open Position (vs HB #3795 21:37 UTC, +1h):**

- **BTCUSD SELL** 0.1351 @ $64,110.45 → current **$63,770.50** = **+$37.34 (+0.86%) 🟢**
  - **3h1m alt** (entered 19:35 UTC today)
  - PnL swing: +$8.28 (HB #3795) → +$37.34 = **+$29.06 IMPROVED** in 1h
  - Price move: $64,110.45 → $63,770.50 = -$339.95 = -0.53% (SHORT profit)
  - Size 0.1351 = 11.7x larger than the closed BTC BUY (0.0294) — aggressive re-sizing post-flip
  - 75.04% alloc — concentrated directional BET but currently paid off with +$37
  - SL buffer unknown from /trades but bot is in normal mode

**Recent Closes (last 24h):**
- ETHUSD closed 22:06:08 UTC = **+$9.18** ✅ (mitigation L#119 giveback pattern)
- BTCUSD closed 19:35:48 UTC = **+$2.15** (small)
- ETHUSD closed 11.07 23:26 UTC = -$126.13 (L#119 givback — yesterday)
- **24h sum: -$114.80** (mostly the old ETH loss; today is +$11.33 offset)

**Notional Exposure:**
- BTC SELL 0.1351 × $63,770.50 = $8,616 = **75.04% balance** ⚠️ concentrated
- Total exposure: 75.04% balance
- Margin worst case (5% SL if BTC rallies): 0.05 × 8,616 = $431 = 3.76% balance — manageable
- L#54 violation pattern: now SHIFTED from ETH to BTC SELL (single instrument 75%)

**Floating: +$37.34 GREEN** (was -$0.12 RED 07:06, then mixed; bot's short thesis working)

**Balance:** $11,479.96 (was $11,430.44 at 07:06 = +$49.52 = +0.43% day, mostly ETH-$126 giveback vs BTC profit)

**Bot CALM Stats:**
- Last entry: 2026-07-12 19:35 UTC = **3h1m ago** (BTC SELL open)
- Last close: 2026-07-12 22:06 UTC = **30m ago** (ETHUSD +$9.18)
- BTC SELL fresh, no bot intervention since open
- ETH cleanly closed, +$9 offsetting yesterday's -$126 partially
- No SL breach
- Bot acting rationally — short thesis aligning with BTC market

**Lessons Applied:**
- L#14 ✓ (post-pivot silent, monitoring)
- L#22 ✓ (Mitternacht passed Mo 00:36 Berlin)
- L#25 ✓ (concentration risky but SL likely in place, bot calm)
- L#35 ✓ (silent, no message)
- L#54 ⚠️ PATTERN SHIFT: ETH violation cleared → BTC SELL at 75% (single-instrument concentration, different from multi-pos violation)
- L#66 ✓ (Marvin offline 89h+ Wochenende-Tiefschlaf ULTRA cap exceeded by 29h)
- L#92 ✓ (Telegram broken 54h+ sustained)
- L#105 ✓ (genuine calm post ETH close, no panic re-entry)
- L#117 ✓ (compact reply)
- L#118 ✓ (Wochenende-Tiefschlaf-Pattern STRONG)
- L#124 ✓ (defensive mode — single position = lower cascade risk)
- L#133 ✓ (was RARE STATE both-green earlier; now different state, green concentrated)

**Status Check:**
- ❌ No SL breach (BTC SELL +$37 buffer)
- ❌ No bot intervention needed
- ❌ No new entries (3h1m since last)
- ❌ No API issue (health 200)
- ❌ Telegram broken 54h+ (L#92)
- ⚠️ Concentration flagged but bot chose this sizing
- ✅ Bot CALM 3h+ post BTC SELL entry, ETH cleanup complete
- ✅ Today +$11.33 realized offsetting yesterday's -$126 partially

**Allocation Shift Analysis (L#54):**
- Earlier today 07:06: ETH 14.6% + BTC 16.4% = 31% (SAFE ✅)
- Now 22:36: BTC SELL 75% (single position)
- Bot REVERSED LOGIC: from diversified long to concentrated short
- Sizing fix e342771 may not apply to single-direction concentrated bets
- Worth flagging for next wach-window: review whether L#54 should include single-position concentration

**Tool Health:**
- hybrid_search: MISSING binary — flag for Marvin-wach window
- memory_search: DEGRADED (llama.cpp plugin missing) — flag
- tradingbot_api: OK ✅
- weather: OK ✅

**Marvin Status:**
- Offline **89h+** Donnerstag-Mitternacht (L#66 ULTRA cap exceeded by 29h)
- L#118 Wochenende-Tiefschlaf-Pattern STRONG, Mo 00:36 Berlin = post-Mitternacht sleep window
- Telegram BROKEN 54h+ L#92 (unreachable)
- Bei Aktivität: kompakter status report (BTC SELL thesis working, ETH cleanup +$9, Mo Mitternacht passed, allocation pattern shift flagged, tool degradation persistent)

### Decision: HEARTBEAT_OK SILENT
- Mo 00:36 Berlin = post-Mitternacht sleep, Tiefschlaf STRONG
- Marvin offline 89h+ Wochenende-Tiefschlaf, cap exceeded
- Telegram broken 54h+
- BTC SELL +$37 GREEN, bot thesis working
- ETH closed cleanly +$9
- No SL breach, no API issue, bot CALM
- L#54 pattern shift noted but not actionable during Tiefschlaf
- Concentration risk exists but in normal parameters

Nächster HB @ ~23:36 UTC (Mo 01:36 Berlin) — deep sleep, still silent unless SL breach or major move.
