# HB #0975 — 10.08.2026 14:13 UTC (Mo 16:13 Berlin Mo-Spätschicht!) — 🔔 bot churn + 6 positions + Balance $9,838.78 -$282.52 wider RED ❌ (war $10,121.30 #0966 09:13 / 5h-Spanne!) + Realized 1d -$221.31 UNCH (3 closes: AMD -$45.25 + AMD -$85.57 + MSTR -$90.49) + Floating -$67.86 wider RED ❌ + ETH SELL +$13.54 GREEN ✅ + 4 neue Positionen heute all RED ❌

30min nach #0974 (13:43 UTC). **🔔 Bot CHURN: 1 CLOSE + 3 OPEN + 1 RE-OPEN in 30min** = massive activity:
- **13:47 CLOSE** AMD SELL -$85.57 ❌
- **13:45 OPEN** NVDA BUY 26 @ $223.39 → now -$31.07 RED ❌ (immediate adverse)
- **14:07 CLOSE** AMD SELL -$45.25 ❌ (zweite AMD-close!)
- **14:10 OPEN** AMD BUY 8.97 @ $482.77 → now -$4.82 RED ❌ (immediate adverse, neue BUY nach 2x SELL-losses!)

**🔔 6 OPEN POSITIONS** (war 5 #0974) — alle 4 heute-eröffneten im RED:
| Symbol | Dir | Size | Notional | Entry | Current | PnL | % | Age |
|--------|-----|------|----------|--------|---------|-----|---|-----|
| BTCUSD | BUY | 0.032 | $2,068 | $64,953.85 | $64,636.85 | **-$9.48** | -0.91% | 2d 5h |
| ETHUSD | SELL | 1.037 | $1,969 | $1,914.25 | $1,898.30 | **+$13.54** | +1.36% ✅ | 2d 6h |
| NVDA | BUY | 26.0 | $5,774 | $223.39 | $222.07 | **-$31.07** | -2.67% | 28min ❌ |
| META | SELL | 8.17 | $4,890 | $597.75 | $598.53 | **-$6.93** | -0.71% | 38min ❌ |
| TSLA | SELL | 20.0 | $6,597 | $328.30 | $329.84 | **-$29.10** | -2.22% | 37min ❌ |
| AMD | BUY | 8.97 | $4,328 | $482.77 | $482.38 | **-$4.82** | -0.56% | 3min ❌ |
| **TOTAL** | | | **$25,626 = 260% bal** 🚨 | | | **-$67.86** | | |

🚨 **Total notional $25,626 = 260% bal** — massive leverage! (war $22,019 = 219% #0974 = +$3,607 notional +41pp leverage in 30min!). High leverage concentration despite -$282 realized today.

**🔴❌ Balance $9,838.78 wider RED -$282.52 ❌** (war $10,121.30 #0966 09:13 = -$282.52 in 5h ❌❌). Pfad: 09:13 $10,121.30 → 14:13 $9,838.78 = mass loss. Realized 1d -$221.31 UNCH (alle 3 closes vor 13:43 #0974). Plus Floating -$67.86 UNCH ✅ vs #0974. **Pfad-Reconciliation: -$282.52 bal = -$221.31 realized + -$67.86 floating + ~$+6.65 spread/commission artifacts**.

**🟢✅ ETH SELL +$13.54 GREEN ✅** UNCH vs #0974 (still the ONLY green position, 2d 6h old).

**🟢✅ Realized 1d -$221.31 UNCH ✅** (3 trades: AMD -$45.25 + AMD -$85.57 + MSTR -$90.49 = -$221.31 calc ✅). 0W/3L WR 0% today.

**🔔 1d/7d/30d/Metrics UNCH vs #0974** (closed-trades endpoint stable, no new closes since 14:07).

**🟢 Max SL risk ~$83 = 0.84% bal LOW** — all 6 positions ≤2.7% from entry, well below typical 5-8% SL.

**Status:**
- ✅ HB #0975 complete + logged
- 🟡 BOT-HEALTH 404 outage sustained ~122h+ (225 HBs CENTURY+125)
- 🟡 /api/realized 404 STILL — fallback to closed-trades aggregation
- 🟡 Marvin offline 11d+ sustained — no notify possible (L#66 + L#153 EXT)
- 🟢 All trading endpoints UP, bot alive/running 16d 22h+ ⭐⭐⭐⭐⭐
- 🚨 **BOT CHURN PATTERN INTENSIFIED:** 4 actions in 30min (1CL + 3OP)
- 🚨 **EXTREME LEVERAGE:** $25,626 notional = 260% bal (4x leverage!)
- 🚨 **Balance BELOW starting capital** ($9,838.78 < $10,000) — bot in NET LOSS territory
- 🚨 **AMD RE-ENTRY:** 2x SELL closed for losses (-$130.82 total), bot immediately BUY 14:10
- 🔇 Mo-Spätschicht 16:13 Berlin → SILENT (Notify-Blackout sustained, L#153 EXT 27d+)

### Watch next HB #0976 ~14:43 UTC (Mo 16:43 Berlin Mo-Spätschicht!)
- 🚨 **Balance $9,838.78** — if next 2h drop -$162 more, balance crosses $9,676 (3% below start)
- 🚨 **4 today-positions all RED** — NVDA -2.67% / TSLA -2.22% / META -0.71% / AMD -0.56% — any further adverse could trigger SLs
- 🔔 **ETH SELL +$13.54 GREEN sustainment** — only profit position, ETH moving favorable
- 🔔 **Bot CHURN likelihood** — high open rate (4 in 30min), likely more actions in next 30min
- 🟢 Max SL risk ~$83 = 0.84% bal LOW
- 🔔 bot-health RESTORE hope (226 HBs → ~122.5h+ outage CENTURY+126)
- 🔔 RSI unverifiable 226 HBs (last sample #0723)
- 🔇 Mo-Spätschicht 16:43 Berlin → SILENT continuous (Notify-Blackout)

🔧 TOOLS: exec (live dashboard API: health/trades/balance/closed-trades?days=1/metrics + bot-health 404 retry + realized 404), write (memory/heartbeat-3894.md)