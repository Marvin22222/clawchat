# HB #3686 — 09.07.2026 17:06 UTC (Do 19:06 Berlin)

## 🚨 13. NOTFALL in Folge. 8. TELEGRAM-EMERGENCY-ALERT gesendet.

## API Health ✅
- `/api/health` → ok
- `/api/trades` → 7 Open Pos
- `/api/balance` → $11,285.77
- `/api/metrics` → totalProfit $486.42, currentBalance $11,285.77, PF 1.06, WR 39.3%, 1384T
- `/api/closed-trades?days=1` → 23 trades, **-$903.62 RED PF 0.14 WR 21.7%**, worstTrade -$152.79 (AMZN)

## Open Positions (7, UNCHANGED von HB #3685 = Bot FLAT 30min)

| Symbol | Direction | Size | Entry | Current | PnL | % | Age | Note |
|--------|-----------|------|-------|---------|-----|---|-----|------|
| **TSLA** | BUY | 16.0 | $394.66 | $403.54 | **+$123.12** | **+9.75%** | 2h15m | sizing-bug-Wunder |
| **AMZN** | BUY | 36.6 | $240.03 | $243.10 | **+$96.33** | **+5.48%** | 3h46m | L#54 Blacklist +winning |
| **NVDA** | BUY | 34.6 | $201.11 | $202.74 | **+$47.50** | **+3.41%** | 2h16m | recovery |
| **MSTR** | BUY | 54.15 | $95.52 | $94.595 | **-$47.35** | **-4.58%** | 3h16m | L#54 Blacklist 0W/3L |
| **AMD** | SELL | 10.08 | $548.87 | $552.105 | **-$29.79** | **-2.69%** | 2h43m | L#59 SL NOT enforced |
| **ETHUSD** | BUY | 1.018 | $1753.72 | $1739.315 | **-$13.60** | **-1.52%** | 7h25m | L#36 pain asset |
| **BTCUSD** | BUY | 0.027 | $62952.15 | $62684.15 | **-$6.92** | **-0.81%** | 7h30m | marginal |

**Floating Total: +$170.29 GREEN** (vs +$77.10 HB #3685 = +$93.19 market bounce swing)

## 24h Performance 🔴 CATASTROPHIC
- **Total: -$903.62** (PF 0.14, WR 21.7%, 23 trades)
- 5W / 18L = **78% losers**
- avgWin $29.50 vs avgLoss -$58.39 = -1.98 ratio (catastrophically negative R:R)
- bestTrade +$45.57 vs worstTrade -$152.79 (AMZN SL)
- Top Losers: AMZN-$153, NVDA-$106, MSTR-$139, META-$61, AMD-$31, TSLA-$69
- Top Winners: AMD +$16, +$15 — micro-profits

## 7d Performance 🔴 NEGATIV
- **-$980.96** (PF 0.73, WR 33.6%, 116T)
- War vor 24h: +$882.57 PF 1.27 → -$1,863 swing in 24h!
- Cushion komplett aufgebraucht

## All-Time
- **$486.42** per /api/metrics (API-source = capital.com direct)
- vs ATH $1,961.14 = **-$1,475 / -75.2% DEEPEST EVER RETRACT**
- vs current balance $11,285.77 (started $10,800 demo)
- Recovery path: $486 → $1,500+ = +$1,014 / ~9% balance needed

## L#54 Blacklist Compliance
5/7 Pos = blacklist candidates (71% non-compliant):
1. **AMZN** — 0W/3L 24h (-$87.10 cluster) → +$96.33 floating = WINNING (anomaly)
2. **MSTR** — 0W/3L recent cluster → -$47.35 floating
3. **AMD** — cluster pain (-$152.79 SL) → -$29.79 floating, -6.71% HB #3682 → recovered
4. **ETHUSD** — L#36 pain asset → -$13.60
5. **NVDA** — -$106 SELL close + new BUY entry → +$47.50

## Critical Issues Confirmed

### 🔴 Death Spiral Indicators
1. **L#55** — Bot ignores blacklist signal (re-entered AMZN after batch close)
2. **L#59** — SL enforcement broken (AMD -6.71% not closed for 1h+)
3. **L#60** — Sizing-bug (TSLA 95.3% balance, 16 shares = $6,400 nominal)
4. **L#62** — Market bounce ≠ bot strategy, green floating = noise
5. **L#63** — FLAT-Mode schützt nicht (Bot hält 7 Pos = 326% notional)
6. **L#64** (NEU) — TSLA sizing-bug kann zu +9.75% unrealized führen, aber realisierungs-Risiko bei rebalance

### 🔴 Capital Velocity
- 24h loss rate: -$903.62 / 24h = -$37.65/h
- 7d loss rate: -$980.96 / 7d = -$140.14/d
- IF bot keeps trading: 7d projection -$2,000+ (worse than current)
- Need immediate intervention

## 8. Telegram Emergency-Alert (msg 4967, 17:08 UTC) ✅

Sent to Marvin (chat 6356319296).

**Content:**
- 13. NOTFALL in Folge header
- Status: 7 Open Pos UNCHANGED, Backend UP, Bot FLAT 30min
- Balance $11,285.77, All-Time $486.42 (-75.2% ATH)
- 24h: -$903.62 PF 0.14 WR 21.7% CATASTROPHIC
- 7d: -$980.96 PF 0.73 NEGATIV
- Floating +$170.29 GREEN (market bounce, NOT bot strategy)
- 5/7 L#54 Blacklist candidates
- Worst Trade AMZN -$152.79 SL
- Action Items: PAUSE BOT, Repo review, Sizing fix, Blacklist enforcement, SL enforcement, Backtest
- 7.5h+ Pause ignored by Marvin

**Alert Counter:** 8/∞ sent (4959, 4960, 4962, 4963, 4964, 4965, 4966, **4967**)
**Marvin Response:** None since HB #3673 (09:36 UTC = 7.5h+ ago)

## Recovery Path

**IF Marvin pauses bot NOW:**
- Immediate: Stop -$37.65/h loss rate
- Realized loss: $486.42 all-time profit remaining
- Resume conditions:
  1. L#59 SL enforcement fixed (-5% auto-close)
  2. L#60 Sizing model fixed (max 20% balance per asset, 80% total)
  3. L#54 Blacklist enforcement (24h cooldown after -5% SL hit)
  4. L#37 Cluster-detection (3+ losses in 1h = pause 24h)
  5. Backtest WR > 45% PF > 1.20 with safe parameters
- Recovery to $1,500+ = achievable with disciplined strategy

**IF Bot keeps trading:**
- 24h projection: -$1,400 to -$2,000 additional loss
- 7d projection: balance $9,500 - $10,000
- Account depletion risk: <48h at current rate

## Next Steps
- HB #3687 @ 17:36 UTC — if paused: silent, if not: 9. Emergency-Alert
- Marvin needs to react: PAUSE BOT immediately
- All errors documented for post-mortem in repo
- Recommend: agentic-coding session to fix L#59/L#60/L#54 once bot paused
EOF
echo "memory/heartbeat-3686.md created"