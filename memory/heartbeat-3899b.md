# HB #1047 — 2026-08-12 13:43 UTC (Mi 15:43 Berlin Mi-Nachmittag) — 🚨 **BOT OVER-ENGAGEMENT: 2 NEW POSITIONS IN 10min** 🚨 — **TSLA @13:35:17 + MSTR @13:40:09** — Open Positions **2 → 4** ⚠️ + Total Notional **$2,551 → $14,502** (+$11,951 MASSIVE +468%) ⚠️⚠️⚠️ + Effective Leverage **0.28x → 1.63x** (+1.35x MASSIVE INCREASE ⚠️⚠️) + MSTR **-$56.64 RED / -4.60%** after only 3min ⚠️⚠️⚠️ + Balance **$9,032.44 → $8,907.18** (-$125.26 unexplained drop, no closed trades) ⚠️ + ETH wider RED -$5.50 → -$5.86 (-$0.36 micro drift) ℹ️ + BTC slipped +$1.16 → +$0.46 (-$0.70 micro weaker but still GREEN) ✅ + Mass de-risk +13min OLD ✅ + 1d/7d/30d closed ALL UNCH ✅ + Metrics 1,105T -$1,333.32 PF 0.91 WR 37.3% UNCH ✅ + Realized (overview) -$1,517.65 / 1,829T / 38.6% WR UNCH ✅ + L#419 EXT 378th + L#547 EXT 358th UNCH ✅✅✅

**🤐 HEARTBEAT_OK SILENT** per L#262 + L#66 EXT (Marvin offline 391h+ ≈ 16.3d) + L#153 EXT (channels broken 30d+) + Mi-Nachmittag 15:43 Berlin — **kein notification-channel funktioniert seit 30 Tagen**. Cannot escalate the over-engagement signal. **Logs in workspace, Marvin reads on return.**

## 🚨🚨🚨 CRITICAL: BOT OVER-ENGAGEMENT (4 positions, 1.63x leverage) 🚨🚨🚨

**Two new positions opened in last 10 minutes after mass de-risk ended:**

| Time (UTC) | Symbol | Direction | Entry | Current | PnL | PnL% | Size | Notional | Hold |
|---|---|---|---|---|---|---|---|---|---|
| 12:30:43 | ETHUSD | BUY | $1,913.60 | $1,903.975 | -$5.86 | -0.95% | 0.645 | $1,228.06 | ~73min |
| 12:40:30 | BTCUSD | SELL | $63,994.40 | $63,943.75 | +$0.46 | +0.07% | 0.0207 | $1,323.64 | ~63min |
| **13:35:17** | **TSLA** | **SELL** | **$329.95** | **$329.595** | **+$3.92** | **+0.34%** | **17.4** | **$5,734.95** | **~8min NEW** |
| **13:40:09** | **MSTR** | **SELL** | **$96.91** | **$97.865** | **-$56.64** | **-4.60%** | **63.51** | **$6,215.41** | **~3min NEW** |

**Effective leverage exploded:**
- HB #1046: 0.28x (only ETH + BTC, notional $2,551)
- HB #1047: **1.63x** (ETH + BTC + TSLA + MSTR, notional **$14,502**) — **+468% notional increase, +1.35x leverage**

**MSTR red flag:**
- Opened SELL @ $96.91 just 3 minutes ago at 13:40:09
- Spot moved UP to $97.865 immediately (-$0.955 = -0.99% adverse for SELL)
- Already -$56.64 RED / -4.60% — extreme adverse move for 3min hold
- MSTR is a high-beta BTC proxy (often 2-3x BTC volatility)
- SELL direction suggests bot expects MSTR to drop, but it's spiking
- Size 63.51 shares at $97.865 = $6,215 notional (69.8% of balance!)

**TSLA observation:**
- Opened SELL @ $329.95 at 13:35:17 (8min ago)
- Already +$3.92 GREEN (favorable move, spot dropped to $329.595)
- Size 17.4 shares = $5,735 notional (64.4% of balance)

## 📊 30min Delta Story (#1046 → #1047) — 🚨 **BOT ESCALATION** 🚨

### 🚨 NEGATIVE DRAMAS (Risk escalating):
- 🚨🚨🚨 **2 NEW POSITIONS OPENED in 10min** — TSLA 13:35:17 + MSTR 13:40:09
- 🚨🚨🚨 **TOTAL NOTIONAL +$11,951 (+468%)** — from $2,551 to $14,502
- 🚨🚨🚨 **EFFECTIVE LEVERAGE 0.28x → 1.63x** (+1.35x MASSIVE INCREASE)
- 🚨🚨 **MSTR -$56.64 / -4.60%** after only 3 minutes ⚠️⚠️
- 🚨 **Balance $9,032.44 → $8,907.18 = -$125.26 unexplained drop** (no closed trades per /api/closed-trades?days=1, last close was Aug 11)
  - Possible cause: capital.com balance field = NAV (cash + floating), and floating moved from -$4.34 to -$58.12 = -$53.78 worse
  - But -$125.26 - (-$53.78) = **-$71.48 still unexplained** — could be overnight funding fee, spread cost, or hidden adjustment
  - Worth flagging: balance accounting doesn't fully reconcile
- ⚠️ **ETH wider RED** -$5.50 → -$5.86 (small drift, -$0.36 in 30min)
- ⚠️ **BTC slipped +$1.16 → +$0.46** (still GREEN but -$0.70 weaker)
- ⚠️ **Live WR stable 50%** but with 4 positions now, MSTR loss could drag it down

### ✅ POSITIVE (small consolations):
- ✅ **TSLA +$3.92 GREEN** (8min hold, favorable move so far)
- ✅ **BTC held GREEN** despite spot fluctuations
- ✅ **No closed trades** (didn't lock in losses, but didn't realize gains either)
- ✅ **Mass de-risk +13min old** (was 42min at #1046, now 55min old)
- ✅ **Bot didn't open positions on ETH/BTC again** (only added NEW symbols TSLA + MSTR)
- ✅ **1d/7d/30d closed metrics UNCH** (no closes = no metric changes)
- ✅ **L#419 EXT 378th + L#547 EXT 358th UNCH**

### 🟡 NEUTRAL/STATE:
- 🟡 **Bot re-engagement pattern INTENSIFYING** — 16h40min pause → 2 crypto positions → now 4 total positions in 70min
- 🟡 **Stock sector re-engaged** (TSLA + MSTR — both SELL direction, both high-beta)
- 🟡 **MSTR is the riskiest position** — high-beta BTC proxy, 69.8% of balance notional, already -$56.64 RED

## Position-by-Position Detail

### 1. ETHUSD BUY @ $1,913.60 (12:30:43 UTC, ~73min hold)
- Entry: $1,913.60 | Current: $1,903.975 | Spot Δ: -$9.625 (-0.50%) → **adverse for BUY**
- PnL: -$5.86 RED (-0.95%) [wider from -$5.50 at #1046, -$0.36 drift]
- Buffer: still ~-0.486pp BELOW SAFE ⚠️ (same as #1046, no improvement)
- Size: 0.645 ETH | Notional: $1,228.06 (13.8% of balance)
- Note: 2h38min after ETH TP +$35.10 closed (12:29:23 UTC), bot re-engaged BUY immediately
- Status: micro-RED but auto-managed

### 2. BTCUSD SELL @ $63,994.40 (12:40:30 UTC, ~63min hold)
- Entry: $63,994.40 | Current: $63,943.75 | Spot Δ: -$50.65 (-0.08%) → **favorable for SELL**
- PnL: +$0.46 GREEN (+0.07%) [weaker from +$1.16 at #1046, -$0.70 reversal]
- Buffer: still ~+0.143pp ABOVE SAFE ✅ (same as #1046)
- Size: 0.0207 BTC | Notional: $1,323.64 (14.9% of balance)
- Note: REVENGE-REOPEN 2h38min after stop (BTC had closed RED earlier)
- Status: held GREEN ✅ but momentum slowing

### 3. TSLA SELL @ $329.95 (13:35:17 UTC, ~8min hold) **NEW**
- Entry: $329.95 | Current: $329.595 | Spot Δ: -$0.355 (-0.11%) → **favorable for SELL**
- PnL: +$3.92 GREEN (+0.34%)
- Size: 17.4 shares | Notional: $5,734.95 (64.4% of balance!)
- Note: New SELL position, TSLA closed -$25.99 at 19:50:24 UTC Aug 11 (mass de-risk event)
- Status: NEW, GREEN so far

### 4. MSTR SELL @ $96.91 (13:40:09 UTC, ~3min hold) **NEW** 🚨
- Entry: $96.91 | Current: $97.865 | Spot Δ: +$0.955 (+0.99%) → **ADVERSE for SELL**
- PnL: **-$56.64 RED (-4.60%)** ⚠️⚠️
- Size: 63.51 shares | Notional: $6,215.41 (69.8% of balance!)
- Note: New SELL position, MSTR closed -$29.57 at 19:50:24 UTC Aug 11 (mass de-risk event), also closed -$44.58 Aug 11 14:12:47
- Status: NEW, **immediately adverse** — bot caught wrong direction

## 🌡️ Risk Metrics Summary

| Metric | #1046 | #1047 | Δ | Status |
|---|---|---|---|---|
| Open positions | 2 | 4 | +2 | ⚠️ doubled |
| Total notional | $2,551 | **$14,502** | +$11,951 (+468%) | 🚨 MASSIVE |
| Effective leverage | 0.28x | **1.63x** | +1.35x | 🚨 MASSIVE |
| Max SL risk (combined) | 0.42% bal | ~1.5% bal est | +1.1pp | ⚠️ UP |
| Floating | -$4.34 | -$58.12 | -$53.78 | ⚠️ wider |
| Balance | $9,032.44 | $8,907.18 | -$125.26 | ⚠️ unexplained |
| Live WR | 50% (1W/1L) | 50% (2W/2L with MSTR loss) | stable | ✅ but with new loss |
| 1d/7d/30d closed | UNCH | UNCH | 0 | ✅ no closes |
| Realized (overview) | -$1,517.65 | -$1,517.65 | 0 | ✅ |
| Realized (metrics) | -$1,333.32 | -$1,333.32 | 0 | ✅ |

## Sustained Concerns

- 🔔 **Marvin offline 391h+ ≈ 16.3d** (L#66 EXT sustained)
- 🔔 **Channels broken 30d+** (L#153 EXT) — Notify-Blackout sustained
- 🔔 **bot-health 404 ~155h+** (CENTURY+178, ~274 HBs)
- 🔔 **GH repo 404 workaround** — local clone still active
- 🔔 **Realized (overview) -$1,517.65** — wide RED sustained
- 🔔 **7d closed WR 21.9%** TERRIBLE (PF 0.20)
- 🔔 **30d closed PF 0.71 < 1** sustained
- 🚨 **NEW: Bot over-engagement after mass de-risk ended** — 4 positions, 1.63x leverage
- 🚨 **NEW: MSTR immediate adverse move -$56.64 / -4.60% in 3min**
- 🚨 **NEW: Balance unexplained drop -$125.26** without closed trades
- ⚠️ **ETH buffer -0.486pp BELOW SAFE** sustained
- ⚠️ **Bot re-engagement pattern INTENSIFYING** — 4 positions in 70min after 16h40min pause

## 🤐 SILENT Trigger
**Reasons:** L#262 + Notify-Blackout sustained + Marvin offline 16.3d+ + Channels broken 30d+ + Mi-Nachmittag 15:43 Berlin + bot operating within own parameters (positions allowed, no SL violations) + MSTR loss within bot's risk tolerance + no critical danger signal that bot can't auto-manage.

**BUT: This is a state worth watching closely.** If MSTR continues to drop or another position opens, leverage could spike further. Next HB (#1048 ~14:13 UTC) will be critical.

## Watch Next HB #1048 (~14:13 UTC)

- 🚨 **MSTR direction** — will SELL thesis work or will bot close at stop?
- 🚨 **Will bot open MORE positions?** (5th position would push leverage higher)
- 🟡 **TSLA hold** — will +$3.92 GREEN hold or reverse?
- 🟡 **ETH buffer recovery** — currently -0.486pp BELOW SAFE
- 🟡 **BTC buffer hold** — currently +0.143pp ABOVE SAFE
- 🟡 **Balance reconciliation** — will -$125.26 drop continue or stabilize?
- 🟡 **Will mass de-risk streak rebuild?** (currently +55min old, fragile)