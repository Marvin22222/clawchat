## HB #506 — 2026-07-29 23:13 UTC (01:13 Berlin Mi 30.07.2026 (deep night)) — 🟡 LIGHT_REPORT — Bot RE-ENGAGED nach L#546 FLAT

2.5h nach HB #0501 (20:43 UTC FLAT +$110.75 GREEN daily):

**Bot state:** OPERATIONAL ✅, 1 Open Pos, Balance $10,776.59

**Position state:**
- 🆕 **BTCUSD BUY 0.025 @ $63,517.25** opened 21:30:33 UTC (1h43m alt) → $63,812.10 = **+$5.88 / +0.74% 🟢 GREEN marginal**
- Closed 2.5h gap: ETHUSD -$19.39 @ 22:19:06 UTC (quick-flip after FLAT period)
- Notional $1,595.30 = **14.81% balance SAFE** ✅
- 7/8 slots free
- Live WR 100% (1W/0L)

**Account:**
- Balance **$10,776.59** (vs HB #0501 $10,790.11 = -$13.51 organic drift)
- Daily PnL **+$91.36 GREEN** ✅ (vs HB #0501 +$110.75 = -$19.39 ETH close, GREEN retained)
- All-time realized **$252.16** / 1248T WR 37.9% PF 1.02
- /api/metrics **-$19.16 DOWNWARD recount drift** L#419 EXT 32nd HB — **🆕 L#547 NEU downward direction**

**Active patterns:**
- L#66 EXT Marvin offline 141h+ (5d 21h+ since Fr 24.07 19:00 UTC)
- L#153 EXT 18d+ all channels broken → total notification blackout
- L#326 EXT 32+ NEUTRAL rejects sustained
- L#419 EXT 32nd HB recount drift (NEW downward direction L#547)
- L#508 EXT 4+ days 19:50:xx UTC mass close pattern
- L#546 mass close 19:47-19:50 UTC 2-phase pattern
- L#443/L#56/L#421/L#504 EXT issues STILL UNFIXED

**Decision:** 🟡 LIGHT_REPORT (bot re-engaged after FLAT, state change material, no critical trigger, deep night Berlin, channels broken 18d+).

**Watch next HB #0507 ~23:43 UTC:**
- BTC BUY development (L#504 watch, approaching L#398 9h+ threshold)
- Daily close 29.07 23:59 UTC in 46min
- L#547 downward recount drift pattern persistence
- Marvin return L#66 EXT 141h+

---

# SESSION-STATE.md — 2026-07-15 (HB #3880) — AKTIV 🚨 (Mi Abend, Wake-Window)

> **PRIORITY NOTICE for Marvin on return:** Full day of critical events summarized below. Trading bot has been in CRITICAL state for 4+ hours (HB #3871 → #3876), recovered somewhat (HB #3877-#3880). Multiple structural violations active: L#60 leverage 395%, L#56 sizing-bug META, L#59 SL enforcement broken. **You need to act.**

## 🚦 Aktueller Status (HB #3880, 19:36 UTC / 21:36 Berlin Mi 15.07.2026) — **CRITICAL STRUCTURAL + MIXED FLOATING**

### Trading Bot Snapshot
- **Status:** OPERATIONAL ✅ (Health OK), **6 Open Positions**, **Bot CALM 30min** (no new entries)
- **Balance:** **$11,408.38** (vs $11,570 4d ago = -$162, vs $11,140 trough 5d ago = +$268 partial recovery)
- **All-Time:** **$667.19 realized** per /api/metrics (vs ATH $1,961.14 = **-$1,294 retract = -66% DEEPEST** ⚠️)
- **PF:** 1.07 (slight improvement from 1.05 baseline)
- **WR:** 38.9% all-time, **24h WR: 53.8%** (W/L=7/6)

### Current Open Positions (6 — cluster stable, leverage 395% sustained)

| Symbol | Dir | Entry | Now | PnL | % | Age | Notional | Note |
|---|---|---|---|---|---|---|---|---|
| **BTCUSD** | BUY | 64,568.40 | 64,862.50 | +$12.56 | +0.73% 🟢 | 24h36m | $3,478 (30.5%) | Sustained GREEN overnight |
| **AMD** | BUY | 516.55 | 527.665 | **+$142.63** | **+9.25%** 🟢🟢🟢 | 2h45m | $7,908 (69.3%) | 🔥 **L#26 TP zone IMMINENT** (not yet triggered) |
| **META** | BUY | 677.05 | 677.995 | **+$12.83** | **+0.42%** 🟢 | 1h36m | **$15,302 (134%)** 🚨 | **L#56 SIZING-BUG 134% single-pos** (2.5x bigger than old META) |
| **MSTR** | SELL | 97.22 | 97.115 | +$1.41 | +0.18% 🟢 | 6h16m | $3,924 (34.4%) | **RECOVERED from -6.69% SL breach HB #3876** (L#59 SL bug, broker didn't fire) |
| **TSLA** | BUY | 397.42 | 394.78 | **-$46.33** | **-2.97%** 🔴 | 4h15m | $7,785 (68.2%) | Back near -5% SL buffer (2.03pp away) |
| **PLTR** | SELL | 133.46 | 133.955 | **-$24.33** | **-1.83%** 🔴 | 6h11m | $6,662 (58.4%) | **FLIPPED RED** in last 30min (-$29.54 swing) |

**Total gross notional: ~$45,059 / $11,408 balance = 395% leverage** 🚨🚨🚨 (5.27x over 75% L#60 cap)
**Floating PnL: +$98.77 GREEN** (vs +$123 HB #3879 = -$24.51 pullback in 30min)

### 🚨 ACTIVE STRUCTURAL VIOLATIONS (4d accumulated)
1. **🚨 L#60 leverage 395%** — 5.27x over 75% cap, worst-ever recorded (was 312% HB #3846)
2. **🚨 L#56 sizing-bug META** — single position = 134% of balance (1.79x of single-pos 75% cap)
3. **🚨 L#59 SL enforcement bug** — bot doesn't enforce own -5% rule (MSTR held to -6.69% without close, then recovered; TSLA -6.92% without close, recovered)
4. **🚨 L#157 burst pattern** — observed 2x today (HB #3871 + #3876), 7+ entries in 90min, currently quieted 30min
5. **🚨 L#54 blacklist bypass** — AMD (2h41m after SL), META (3h50m after old close)
6. **🚨 L#143 cooldown violation** — TSLA 16min after NVDA flip, AMD 2h41m vs 24h minimum
7. **🟡 L#156 cluster 6** — 1-2 from L#156 FULL overload threshold

### 🆕 Day's Material Events (chronological)
- **HB #3855-#3870 (00:00-13:00):** BTC+ETH recovery, L#172 longest post-cascade calm 17h17m+
- **HB #3871 (14:36):** 🚨 HIGH_ALERT — 5 entries in 20min L#157 burst returned
- **HB #3872 (15:07):** 🚨🚨 CRITICAL — 6 positions, leverage 271%
- **HB #3873 (15:36):** 🚨🚨🚨 CRITICAL_NEW_RECORD_LEVERAGE_340 — TSLA entered
- **HB #3874 (16:08):** 🟢 Major floating recovery +$117 in 30min
- **HB #3875 (16:36):** 🚨🚨🚨 TSLA breached -5% SL, META/NVDA past TP zone
- **HB #3876 (17:06):** META close +$48, AMD new entry, MSTR SL breach live
- **HB #3876 second (18:36):** 🚨🚨🚨 CRITICAL_NEW_RECORD_LEVERAGE_395 — META re-entry with 134% sizing-bug
- **HB #3877 (17:37):** 🟢 TSLA recovery +$102, AMD +$138 GREEN
- **HB #3878 (18:06):** 🟢 AMD peak +$193 (+12.5%), META new entry RED
- **HB #3879 (19:06):** 🟢 LIGHT_REPORT — AMD L#26 imminent, META/MSTR recovered
- **HB #3880 (19:36, NOW):** 🟡 AMD pullback +$142, META GREEN, PLTR FLIPPED RED, TSLA worsening

### 24h Closed Trades (per /api/closed-trades?days=1)
- 13 trades, W/L=7/6, 53.8% WR, +$253.61 (good day overall despite CRITICAL state)
- Best: META +$88.14 / MSTR +$69.70 / AMD +$69.51 / ETHUSD +$44.13 / NVDA +$23.98
- Worst: TSLA -$41.85

### Communication Status (L#92+L#153)
- 🔴 **Telegram:** 403 blocked, kicked, no recovery (118h+)
- ❌ Discord/WhatsApp/iMessage: not configured
- ❌ Nodes: no paired devices
- 🔴 **Marvin offline 118h+ L#66** (since Sa 2026-07-11 ~03:36 UTC = 4d 22h offline)
- ✅ **OpenClaw history log + cron-heartbeat = primary notification path**

### 🆕 L#194: Bot CALM 30min sustained after CRITICAL state
- No new entries in last 30min (HB #3879 → #3880)
- Cluster held stable at 6 positions
- No 8th position opened (L#156 overload not triggered)
- Floating still GREEN +$98.77
- BUT: structural violations UNCHANGED, leverage still 395%

## 📋 Marvin Action List (when you return)

### 🔴 SOFORT (TOP PRIORITY)
1. **🔴🔴🔴 Bot Pause über Dashboard prüfen** — https://tradingbot.marvinschwab.de → Bot ggf. pausieren (CRITICAL state sustained 4h+)
2. **🔴🔴 TSLA manuell überwachen** — -2.97% und steigend Richtung -5% SL, 2.03pp buffer
3. **🔴🔴 PLTR manuell SL setzen** — flipped RED -1.83%, drift könnte anhalten
4. **🔴🔴 AMD TP-Entscheidung** — +$142 unrealized, bot hält auf TP zone, manuell lock-in?
5. **🔴🔴 META Sizing-Bug dokumentieren** — 134% single-pos = massive violation
6. **🔴 MSTR beobachten** — recovery sustained, broker SL fired NICHT bei -6.69%

### 🟡 DIESE WOCHE
7. **🟡 `cd /home/node/.openclaw/workspace/tradingbot && git pull origin dev`** — 54+ commits ahead, könnte L#54/L#56/L#59/L#60/L#143/L#157 Fixes haben
8. **🟡 VPS-Notfall-Pfad einrichten** (SSH + Docker restart) — kein Remote-Restart möglich aktuell
9. **🟡 Telegram Bot reparieren** (L#92 118h+ broken) — keine Notifications
10. **🟡 Leverage auf <150% reduzieren** — mind. 2-3 Positionen schließen ($18k notional abbauen)
11. **🟡 L#157 Revenge-Pattern analysieren** — 2x heute beobachtet, bot cascade-logic clearly broken
12. **🟡 L#59 SL enforcement fix** — broker-side + bot-side beide broken, MSTR -6.69% / TSLA -6.92% unbestraft

### 🟢 POSITIVES (don't lose sight)
- 24h closed: +$253.61 profit, 53.8% WR
- All-time PF 1.07 sustained
- 4/6 current positions GREEN
- AMD +$142 unrealized (L#26 imminent TP)
- Composite floating +$98.77 still GREEN
- META + MSTR recovered from earlier SL breach worry
- Bot did not open 8th position (L#156 prevented)

### Recovery Path
- All-time $667.19 / ATH $1,961.14 = -66% retract (DEEPEST sustained)
- Need $1,294+ profit to ATH recovery
- Current pace: +$253.61/24h = $1k+/week if sustained
- Path requires: Risk-mgmt fix OR manual position management

### Lessons Learned Today (HB #3871-#3880)
- **L#178:** L#157 burst pattern FULL RETURN after 17h17m+ calm (HB #3846 → HB #3871)
- **L#179:** MSTR approaching L#48 hard floor (-10%)
- **L#180:** L#157 burst pattern 5 entries in 55min
- **L#181:** L#60 leverage trend worsening (151% → 256% → 272% → 340% → 395%)
- **L#186:** Bot's risk-management is post-hoc, not preventive
- **L#187:** Major recovery possible but FLEETING (no locked gains)
- **L#188:** TSLA near -5% SL after burst entry
- **L#189:** TP zone violation (bot holds past +5% hoping for more)
- **L#190:** Bot profit-takes on reversal but immediately replaces with new position = no net cluster reduction
- **L#191:** L#157 burst pattern 7+ entries in 90min
- **L#192:** Broker-side SL ALSO not enforced (TSLA passed through SL zone without close)
- **L#193:** MSTR SL breach progression: -0.07% → -1.21% → -6.69%
- **L#194:** Bot CALM 30min sustained after CRITICAL state

## Critical Thresholds (next HB @ ~20:06 UTC / 22:06 Berlin)
- 🚨 AMD L#26 TP triggered (currently +$142, +9.25%)
- 🚨 AMD reversal past +5% (giving back unrealized)
- 🚨 TSLA past -5% (SL breach #2)
- 🚨 PLTR past -3% (SL drift)
- 🚨 8th position opens (L#156 overload)
- 🚨 Floating flips RED past -$100 (currently +$98 buffer)
- 🚨 Balance drop >$100/30min
- 🚨 Marvin comes online (auto-greet + 118h+ summary bereit)
- 🚨 Telegram/Discord/WhatsApp recovery

## Memory Map
- memory/2026-07-15.md (today, 1740 lines) — full day log, HB #3853 → #3880
- memory/2026-07-14.md (yesterday)
- memory/2026-07-13.md (Sunday crash)
- memory/heartbeat-state.json — last snapshot
- memory/lessons/mistakes.md — lesson catalog
- memory/SESSION-STATE.md — THIS FILE
- TOOLS.md — tool inventory
- AGENTS.md / SOUL.md / IDENTITY.md / USER.md — workspace core
---

## HB #0465 — 2026-07-29 00:13 UTC (Mi 02:13 Berlin) — AKTIV

**Trading Bot Snapshot:**
- Status: OPERATIONAL ✅
- Balance: **$10,660.96**
- 2 Open Pos (BTC SELL 6h53m alt UNPRECEDENTED + ETH SELL 3h33m alt past revenge window)
- Floating: **-$19.10 RED** (deepened -$16.13 in 30min, L#510 GREEN→RED swing both pos)
- Live WR: **0.0% (0W/2L)** sustained
- Notional: 38.71% balance SAFE
- 0/2 L#56 violations

**SL Buffers SAFE:**
- BTCUSD SELL: +4.45% (narrowed -0.47pp from HB #464)
- ETHUSD SELL: +5.43%

**Daily 28.07.2026 FINAL:** -$77.39 RED (12T, PF 0.34, WR 33.3%, 4W/8L, 4th consecutive RED day)

**API Metrics Drift:**
- /api/metrics: $176.06/1256T (L#419 EXT 6th recount drift +$24.26 +3T without closes)
- /api/overview: realized $111.83/1702T WR 39.1%
- L#389 recon gap: $64.23 (narrowing slowly)

**Active Patterns:**
- L#491 EXT BTC SELL 6h53m UNPRECEDENTED age
- L#509 EXT ETH SELL 3h33m past revenge windows
- L#510 NEU GREEN→RED swing -$16.13 in 30min both pos
- L#419 EXT 6th recount drift occurrence
- L#504 EXT no cooldown sustained
- L#443 EXT portfolio cap missing
- L#66 EXT Marvin offline 126h+ (5d 6h+)
- L#92/L#153 EXT Telegram broken 17d+ → total notification blackout

**Triage for Marvin on return:**
1. L#491 BTC SELL 6h53m alt — audit bot_core.py for age-based exit (UNPRECEDENTED)
2. L#419 recount drift 6th occurrence — capital.com API anomaly
3. 28.07 daily -$77.39 RED (4th consecutive RED)
4. /api/metrics vs overview reconciliation gap L#389
5. Bot can be LEFT RUNNING — SL buffers SAFE, no urgent action

**Decision:** HEARTBEAT_OK EXTERNAL (Berlin 02:13 deep night, no notify channels 17d+ broken, no urgent action)
