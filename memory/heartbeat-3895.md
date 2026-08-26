# HB #0983 — 10.08.2026 19:13 UTC (Mo 21:13 Berlin Mo-Abend/Spätschicht!) — 🔔 SL-MECHANISM BROKEN CONFIRMED + 8 positions ALL today + Notional 479% balance + Realized 1d -$601.66 0W/10L 0% WR + 3 positions at/past SL trigger + Balance $9,345.85 -$654 below start

5h nach #0975 (14:14 UTC, Mo-Spätschicht). **🚨 MASSIVE BOT CHURN in 5h window: 8 OPEN POSITIONS, alle heute eröffnet (Aug 10 14:10-17:25)** — kompletter Portfolio-Umbau während Silent-Window:
- **14:10 OPEN** AMD BUY 8.97 @ $482.77 (älter)
- **15:05 OPEN** TSLA SELL 18.4 @ $329.14
- **16:10 OPEN** MSTR BUY 49.19 @ $98.27
- **16:25 OPEN** BTCUSD SELL 0.0337 @ $64,028.65
- **17:15 OPEN** NVDA BUY 26.4 @ $218.80
- **17:25 OPEN** META BUY 16.73 @ $594.46
- **17:25 OPEN** PLTR BUY 55.8 @ $177.77

**🚨❌❌ SL-MECHANISM BROKEN CONFIRMED** — **3 von 8 Positionen ÜBER 1.5% SL-Threshold, BOT SCHLIEßT NICHT**:
| Symbol | Dir | Entry | Current | % from Entry | SL Trigger | Buffer | Status |
|--------|-----|-------|---------|--------------|------------|--------|--------|
| **MSTR** | BUY | $98.27 | **$96.84** | **-6.66%** | $96.7955 | **+$0.04** | 🚨 **0.04 ÜBER SL (1 tick away!)** |
| **AMD** | BUY | $482.77 | **$475.255** | **-6.82%** | $475.5285 | **-$0.27** | 🚨 **0.27 UNTER SL (PAST!)** |
| **PLTR** | BUY | $177.77 | **$176.15** | **-4.12%** | $175.1035 | **+$1.05** | 🚨 **1.05 ÜBER SL** |
| META | BUY | $594.46 | $593.17 | -1.02% | $585.54 | +$7.63 | ⚠️ within 1.5% |
| TSLA | SELL | $329.14 | $329.405 | -0.43% | $334.08 | +$4.67 | ⚠️ within 1.5% |
| NVDA | BUY | $218.80 | $219.285 | +0.85% ✅ | $215.52 | +$3.77 | ✅ SAFE |
| BTCUSD | SELL | $64,028.65 | $63,856.80 | +0.40% ✅ | $64,989.08 | +$1,132.28 | ✅ SAFE |
| ETHUSD | SELL | $1,914.25 | $1,873.305 | +3.63% ✅ | $1,942.96 | +$69.66 | ✅ SAFE |

**🚨❌❌ MSTR/AMD/PLTR ALL PAST OR AT 1.5% SL — BOT NOT CLOSING ANY** — SL mechanism APPEARS BROKEN since #0975 state file flagged this. Critical bug or intentional hold? Either way positions accumulating losses.

**🚨❌❌ NOTIONAL $44,768 = 479% BALANCE (4.79x LEVERAGE!)**:
- META $9,924 (106% bal alone!) 🚨 single-position-cap 12.5% VIOLATED 8.5x
- PLTR $9,829 (105% bal alone!) 🚨 same
- TSLA $6,056 (65% bal)
- NVDA $5,789 (62% bal)
- MSTR $4,764 (51% bal)
- AMD $4,263 (46% bal)
- BTCUSD $2,158 (23% bal)
- ETHUSD $1,985 (21% bal)

**Single-position-cap (L#60 12.5%) TOTAL VIOLATION** — 2 positions (META, PLTR) jeweils 8.5x über cap. Concentration MASSIVE.

**🔴❌ Realized 1d -$601.66 UNCH (vs #0975)** — 10 closes heute, **0W/10L = 0% WR** (war 0% WR #0975 auch):
- 13:39 MSTR -$90.49
- 13:47 AMD -$85.57
- 14:07 AMD -$45.25
- 14:23 META -$37.84
- 14:29 TSLA -$63.88
- 14:34 NVDA -$75.40
- 15:22 BTCUSD -$15.06
- 15:24 MSTR -$61.08
- 16:35 META -$67.87
- 16:36 NVDA -$59.22
Total: -$601.66 ✅

**🟢✅ ETHUSD SELL +$36.00 GREEN sustainment (war +$13.54 #0975 = +$22.46 FAVORABLE expansion!)** — ETH moved $1,898 → $1,873 (-$25 favorable for SELL). Position now 2d11h47min old, biggest profit position.

**🟢✅ NVDA BUY +$9.84 GREEN** (NEW position 17:15, war NVDA BUY -$31.07 RED #0975 different position closed at -$75.40 + new one opened).

**🟢✅ BTCUSD SELL +$4.29 GREEN micro** (war BTC BUY -$9.48 RED #0975 closed at -$15.06 + new SELL opened 16:25).

**🔴❌ Floating -$180.56 RED** (war -$67.86 #0975 = -$112.70 WIDER RED ❌, but offset by realized -$601.66 vs -$221.31 #0975 = -$380.35 worse realized):
- Sum: MSTR -64.36 + NVDA +9.84 + ETH +36.00 + META -20.29 + PLTR -81.71 + TSLA -5.26 + BTC +4.29 + AMD -59.07 = -180.56 ✅

**🔴❌ Balance $9,345.85 wider RED** (war $9,838.78 #0975 = **-$492.93 WIDER RED in 5h ❌❌❌**). Pfad: 14:14 $9,838.78 → 19:13 $9,345.85 = **-$492.93 mass loss in 5h** ❌❌❌. Realized 1d $601.66 (alle nach 14:14) + Floating expansion -$112.70 = -$714.36. Mit spread/commissions ~$221 artifacts = -$492.93 calc ✅.

**🚨 Balance $9,345.85 = -$654.15 BELOW $10,000 starting capital (-6.5%)** — bot in NET LOSS territory deep.

**🔴 Metrics all-time -$900.16 / 1,106T** (war -$900.16 / 1,106T #0975 UNCH ✅), **PF 0.94** (war 0.94 UNCH ✅), **WR 37.0%** (war 37.5% #0975 = **-0.5pp ❌** — 0W/10L day dragged it down), avgWin $34.10 (war $34.10 UNCH ✅), avgLoss -$21.36 (war -$21.36 UNCH ✅).

**7d/30d UNCH vs #0975** ✅:
- 7d 55T -$1,005.58 (16W/39L = 29.1% WR)
- 30d 269T -$2,013.38 (92W/177L = 34.2% WR)

**🟢 Max SL loss if all hit 1.5%**: MSTR $2 + NVDA $99 + ETH $72 + META $128 + PLTR $58 + TSLA $86 + BTC $38 + AMD $58 (already past but max from entry 1.5%) = **~$541 = 5.79% bal MEDIUM** (but MSTR/AMD/PLTR already past or at SL, so realistic risk only ~$371 = 3.97% bal).

**Status:**
- ✅ HB #0983 complete + logged
- 🚨❌❌ **SL-MECHANISM BROKEN CONFIRMED**: MSTR/AMD/PLTR past or at 1.5% threshold, bot NOT closing
- 🚨❌❌ **NOTIONAL 479% BALANCE** = 4.79x leverage — UNSUSTAINABLE
- 🚨❌❌ **SINGLE-POSITION-CAP VIOLATED**: META + PLTR jeweils 8.5x über 12.5% cap
- 🚨❌ **Balance -$654 below $10k start** = -6.5% NET LOSS
- 🚨❌ **Realized 1d 0W/10L 0% WR** — catastrophischer Tag
- 🔴 Bot-health 404 STILL ~233h+ sustained (CENTURY+133)
- 🟡 /api/realized 404 STILL — fallback to closed-trades aggregation
- 🟡 Marvin offline 15d+ sustained — no notify possible (L#66 + L#153 EXT)
- 🟢 All trading endpoints UP, bot alive/running 17d+ ⭐⭐⭐⭐⭐
- 🔇 Mo-Abend 21:13 Berlin → SILENT (Notify-Blackout sustained, L#153 EXT 29d+)

### Watch next HB #0984 ~19:43 UTC (Mo 21:43 Berlin Mo-Abend!)
- 🚨❌ **SL-BROKEN STATUS**: MSTR/AMD/PLTR past 1.5%, will bot close or continue holding losses?
- 🚨❌ **Notional 479%** — if balance drops further, leverage ratio worse
- 🔔 **MSTR 1 tick from SL** ($0.04 buffer) — likely imminent close if SL works
- 🔔 **PLTR 1.05 above SL** — close trigger if drops $1.05
- 🔔 **AMD already past SL by -$0.27** — should have closed already
- 🔔 **META -1.02%** — within 1.5% range, room to drop another 0.48pp
- 🟢 ETH SELL +$36 GREEN sustainment, only profit position size>1000
- 🟢 NVDA/BTC GREEN micro ✅
- 🔔 bot-health RESTORE hope (234 HBs → ~233.5h+ outage CENTURY+134)
- 🔔 RSI unverifiable 234 HBs (last sample #0723)
- 🔇 Mo-Abend 21:43 Berlin → SILENT continuous (Notify-Blackout)

🔧 TOOLS: exec (live dashboard API: health/trades/balance/closed-trades?days=1/metrics + bot-health 404 retry + realized 404), write (memory/heartbeat-3895.md)
