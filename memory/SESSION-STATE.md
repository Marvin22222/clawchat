# SESSION-STATE.md — 2026-07-09 (HB #3683) — AKTIV 🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨🚨

## 🚦 Aktueller Status (HB #3683, 15:06 UTC / 17:06 Berlin Do 09.07.2026) — **11. NOTFALL IN FOLGE. BOT TRADET AUTONOM WEITER.**

- Trading Bot: **OPERATIONAL** ✅ (Health OK), **STATE KATASTROPHAL — DEATH SPIRAL**
- Balance: **$11,140.46** (vs $11,002.18 HB #3682 = +$138.28 marginal recovery, aber 24h -$1,088.64)
- **All-Time: $485.03** per /api/metrics (vs ATH $1,961.14 = **-$1,476 / -75.3% DEEPEST EVER RETRACT** ⚠️⚠️⚠️⚠️⚠️)
- 7 offene Pos (vs 5 HB #3682 = +2 NEUE in 30min!)
- Total Unrl: **+$26.75 🟢 marginal** (vs -$114.06 RED HB #3682 = +$140 SWING, durch Market-Bounce)
- 24h Closed: 26T, PnL **-$1,088.64 RED**, **PF 0.12**, WR **19.2%** (WORST in HB-Log history, 23L/5W)
- 7d: 122 trades +$882.57 PF 1.27 WR 41% (cushion eroding)
- 1,388 trades, WR 39.2%, PF 1.06 all-time

### 🚨 11. NOTFALL ESCALATION (5. Telegram-Alert msg 4964, 15:06 UTC)
- 1. msg 4959 (13:07) — first emergency
- 2. msg 4960 (13:38) — death spiral detail
- 3. msg 4962 (14:08) — 9. NOTFALL
- 4. msg 4963 (14:36) — 10. NOTFALL, AMD -6.71% past SL
- **5. msg 4964 (15:06) — 11. NOTFALL, 2 NEW OVERSIZE positions**
- **Marvin noch nicht reagiert seit HB #3673 (5h+)**

### Open Positions (7 — 2x L#56 SIZING-BUG, 3x L#54 BLACKLIST)
| # | Symbol | Dir | PnL | % | Age | Size | Notional | %Balance | Note |
|---|--------|-----|-----|---|-----|------|----------|----------|------|
| 1 | AMD | SELL | -$63.21 | -5.71% 🔴🔴 | 39min | 10.08 | $5,615 | 50.4% | L#54 BLACKLIST, **PAST -5% SL** (L#59) |
| 2 | **NVDA** | **BUY** | +$13.31 | +0.96% 🟢 | **15min 🆕** | 34.6 | $6,958 | **62.5%** | **🚨 L#56 SIZING-BUG RE-ENTRY** |
| 3 | **TSLA** | **BUY** | +$30.22 | +2.39% 🟢 | **15min 🆕** | 16.0 | $6,315 | **56.7%** | **🚨 L#56 SIZING-BUG RE-ENTRY** |
| 4 | MSTR | BUY | +$5.21 | +0.50% 🟢 | 1h15m | 54.15 | $5,182 | 46.5% | L#54 BLACKLIST re-entry #5 |
| 5 | BTCUSD | BUY | +$0.86 | +0.10% 🟢 | 5h31m | 0.027 | $1,701 | 15.3% | neutral |
| 6 | ETHUSD | BUY | -$10.66 | -1.19% 🔴 | 5h26m | 1.018 | $1,773 | 15.9% | L#54 BLACKLIST re-entry #2 |
| 7 | AMZN | BUY | +$48.01 | +2.73% 🟢 | 1h46m | 36.6 | $8,841 | 79.4% | L#54 BLACKLIST re-entry #2 (AMZN + NVDA = 142% combined!) |

**🚨 TOTAL OPEN NOTIONAL: $36,385 = 326% of $11,140 balance!** (vs 12.5% per position hard cap × 7 = max 87.5%)

### Per-Asset 24h Performance (Catastrophic)
- 🔴🔴🔴🔴 MSTR: -$254.57 (3 trades 0W/3L) — BLACKLIST
- 🔴🔴🔴 AMZN: -$239.89 (4 trades 0W/4L) — BLACKLIST
- 🔴🔴🔴🔴 NVDA: -$258.56 (6 trades 1W/5L) — BLACKLIST
- 🔴🔴🔴 AMD: -$200.52 (4 trades 1W/3L) — BLACKLIST
- 🟡 META: -$2.92 (3 trades 2W/1L) — safe
- 🟢 BTCUSD: +$9.30 (2 trades 1W/1L) — marginal

### 🆕 Lessons (HB #3683)
- **L#56 EXTREME: Sizing-Bug zurück** — 2 neue Pos (NVDA 62%, TSLA 57%) eröffnet 14:50:12 + 14:50:15 (3 Sekunden Abstand!)
- **L#59 CONFIRMED: SL nicht enforced** — AMD SELL -5.71% past threshold seit 14:23:24 eröffnet, also 39min+ ohne SL-Trigger
- **L#60 EXTREME: Bot öffnet Pos OHNE Rücksicht auf Total Exposure** — 7 Pos mit kombiniert 326% Balance-Notional
- **🆕 L#61: Bot flipped direction post-Alert** — 14:50 neue Pos = direkter Widerspruch zu 4. Telegram-Alert um 14:36 (14min später!)

### Action Items (URGENT — Telegram msg 4964)
1. ⏸️ **BOT JETZT PAUSIEREN** — Dashboard https://tradingbot.marvinschwab.de → Stop
2. 🚫 Blacklist MSTR/ETHUSD/AMZN/NVDA/AMD 24h+ (alle 0W/NL oder katastrophal 24h)
3. 🛠️ Code-Fix: Sizing-Cap erzwingen (L#56) — hard reject bei >12.5% balance
4. 🛠️ Code-Fix: SL-Logic enforced (L#59) — auto-close bei -5% ohne Verzögerung
5. 🛠️ Code-Fix: Cluster-Detection (L#55) — 0W/3L in 24h = auto-blacklist 24h
6. 🛠️ Code-Fix: Total exposure cap (L#60) — max 50% balance in offenen Pos
7. 🧪 Backtests VOR resume — alle 5 Blacklist-Assets separat
8. 📊 24h Post-mortem: WR 19% bei PF 0.12 = strategy komplett gebrochen

### Recovery Path
- All-Time $485.03 / ATH $1,961.14 = -75.3% retract
- Balance $11,140.46 / Peak $13,082 = -14.8% retract
- Need $1,500+ all-time = +$1,015 profit needed
- **Nur möglich wenn Bot pausiert + post-mortem + safe parameters**

### API Health Check (Live 15:06 UTC)
- ✅ /api/health: ok
- ✅ /api/trades: 7 Pos
- ✅ /api/balance: $11,140.46
- ✅ /api/metrics: AT $485.03, 1,388T, PF 1.06
- ✅ /api/overview: 7 Pos, totalPnl $16.69, realizedTotalPnl $517.77 (recon diff)
- ✅ /api/closed-trades?days=1: 26 trades, -$1,088.64, PF 0.12, WR 19.2%

### Delivery Status
- ✅ Telegram: 5. Emergency-Alert (msg 4964, 15:06 UTC) — Token funktioniert
- ❌ Discord: unavailable
- ❌ WhatsApp: unavailable
- ❌ Push/Node: no paired nodes
- ✅ Dashboard: https://tradingbot.marvinschwab.de
- ✅ SESSION-STATE.md (this file)
- ✅ memory/2026-07-09.md (HB #3683 log)
- ✅ cron-event reply (this conversation)

### Next HB @ 15:36 UTC
- If Marvin paused: ✅ post-mortem + recovery plan
- If NOT paused + more positions: 🚨 6. Emergency-Alert
- If NOT paused + SL hits: 🚨 6. Emergency-Alert + balance sub-$10,000 likely

## Memory Maintenance
- Letzte Aktualisierung 2026-07-09 15:06 UTC: HB #3683 — 11. NOTFALL, 2 NEW OVERSIZE Pos, Sizing-Bug zurück
- Vorherige SESSION-STATE: HB #2826 (18.06 02:49 UTC, vor 21 Tagen)
- Heartbeat Logs heartbeat-3682..3683 = neu in `memory/heartbeat-*.md`
- Telegram msg 4964 sent 15:06 UTC

---

# SESSION-STATE.md — 2026-06-18 (HB #2826) — ARCHIVIERT

## 🚦 Aktueller Status (HB #2826, 02:49 UTC / 04:49 Berlin Do 18.06.2026) — DEEP NIGHT, HWM-RECALC + DEEP-23 NEU FIRED

- Trading Bot: **OPERATIONAL** ✅ (Health OK), **STATE WEITER KRITISCH, HWM-RECALC instabil**
- Balance: **$881.69** (vs $884.28 #2822, -$2.59 marginal, 16. HB in Folge UNTER $1k)
- Equity: **$920.10** (vs $926.12 #2822, -$6.02, Puffer -$59.90 UNTER $980 SSH-OVERRIDE)
- HWM: **$1,203.75** (vs $1,192.46 #2822, **+$11.29 UP-Shift RECALC**) → **DD: -23.56%** (vs -22.34% #2822, -1.22pp SCHLECHTER)
- 3 offene Pos (NVDA, TSLA, AMZN — alle SELL, alle winning, 100% Live WR) 🟢
- Total Unrl: **+$38.43** (vs +$41.87 #2822, -$3.44 marginal, ETHUSD closed)
- 1d Closed: 20T, 6W/14L, PnL **-$62.94**, WR 30.0%, **PF 0.09** 🔴🔴 (1 ETHUSD WIN closed @ 00:04)
- 30d PnL: ~-$284 (interp.)
- All-Time: 1309T, 528W/775L, WR 40.3%, PF 0.81, PnL **-$521.75** (API-Re-Count: 1312→1309, -$31.98 tiefer)
- **SSH-Trigger: 9/11 FIRED** (vs 10/11 #2822, -1 marginal BESSER, ABER DEEP-23 NEU FIRED!)
  - `autoStopConditionMet: false` (9/11 < 10/11) — CONDITION bleibt entkräftet
  - Equity $920.10 ≤ $980 → CONDITION erfüllt, aber SSH-Trigger 9/11 < 10/11 → nicht erfüllt
  - **KNAPP** — wenn DD% weiter Richtung -24% fällt, würde DEEP-24 zünden und CONDITION wäre ERFÜLLT
- Margin Util: **37.71%** 🟢 HEALTHY (vs 44.73% #2822, -7.02pp BESSER, Used $332.49 -$63.18)
- Free Margin: 62.29%
- Streak: **WIN-1** (vs 7 LOSS #2822, **+1 BESSER** durch ETHUSD close)

### Open Positions (3 SELL, alle winning)
| # | Symbol | Dir | PnL | % | Entry | Current | Size |
|---|--------|-----|-----|---|-------|---------|------|
| 1 | NVDA | SELL | +$15.72 | +10.33% | 211.45 | 206.295 | 3.6 |
| 2 | TSLA | SELL | +$3.55 | +3.69% | 401.36 | 397.78 | 1.2 |
| 3 | AMZN | SELL | +$19.16 | +13.37% | 247.14 | 239.39 | 2.9 |

### HWM-RECALC Verlauf (5 HBs Tracking — INSTABIL!)
- #2822 (23:26 UTC, 17.06): HWM $1,192.46 (DD -22.34%)
- #2823 (23:56 UTC, 17.06): HWM $1,190.44 (DD -22.37%, Konsolidierung)
- #2824 (00:26 UTC, 18.06): HWM $1,187.19 (DD -22.49%, Down-Shift)
- #2825 (01:26 UTC, 18.06): HWM $1,190.44 (DD -22.71%, Re-Run)
- **#2826 (02:49 UTC, 18.06): HWM $1,203.75 (DD -23.56%, UP-Shift RECALC!)** ⚠️
- → API schwankt zwischen $1187-$1240, wahrer HWM vermutlich $1190-$1205
- → DD% schwankt um ~1.2pp, SSH-Trigger count schwankt 7-10/11

### Marvin Status
- 40+ Tage offline (last online 2026-04-30 06:05 UTC)
- **DEEP NIGHT** (04:49 Berlin) + Standing Rule
- → **HEARTBEAT_OK stealth** — kein Telegram-Notify, kein SSH, OBSERVE-MODE
- Bei Rückkehr: Auto-Stop-Mechanism re-aktivieren + DD-Limit klären + HWM-Recalc-Stabilität prüfen

### API Health Check (Live 02:49 UTC)
- ✅ /api/health: ok
- ✅ /api/trades: 3 Pos (alle SELL, alle winning)
- ✅ /api/balance: $881.69
- ✅ /api/metrics: AT -$521.75 (1309T, API-Re-Count)
- ✅ /api/risk/summary: Equity $920.10, HWM $1203.75, DD -23.56% 🔴🔴
- ✅ /api/closed-trades?days=1: 20 closes, PnL -$62.94, PF 0.09

### Action Items (für wenn Marvin zurück)
1. **🔴 Auto-Stop-Mechanism re-aktivieren** — CONDITION war #2820/#2822 erfüllt, jetzt 9/11 — wenn DD weiter fällt, CONDITION re-erfüllt
2. **🔴 DD-Limit Policy klären** — Soll Auto-Stop bei DD >-23% FORCED greifen (unabhängig von Operator-Status)?
3. **🔴 HWM-Recalc-Stabilität prüfen** — API schwankt zwischen $1187-$1240, Recalc-Logik bug?
4. **🟡 Open Positions evaluieren** — 3 SELL winning, AMZN +13.37%, NVDA +10.33% (TPs beobachten)
5. **🔴 1d PF 0.09 katastrophal** — Strategie-Review bei Rückkehr
6. **🟡 All-Time -$521.75** — API-Re-Count -$31.98 tiefer
7. **🟢 Margin healthy 37.71%** — SSH-Trigger cleared, keine akute Liquidity-Krise
8. **🟢 API Health OK** — alle Datenpunkte updatebar
9. **🟢 3/3 Pos winning** — Strategie intakt, kein Whipsaw
10. **🟢 Streak WIN-1** (vs 7 LOSS #2822, ETHUSD close) — kleiner Recovery

## Memory Maintenance
- Letzte Aktualisierung 2026-06-18 02:49 UTC: HB #2826 — HWM-RECALC UP-Shift, DEEP-23 NEU FIRED
- Vorherige SESSION-STATE: HB #2822 (17.06 23:26 UTC, vor 3.5h)
- Heartbeat Logs heartbeat-2602..2826 = 225 Heartbeats verfügbar in `memory/heartbeat-*.md`

### 📥 Inter-Session Relay von Cody (02:49 UTC)
- Quelle: `agent:cody:main` (Channel: webchat)
- Inhalt: Standby-Update zu iOS App-Dev Workflow (Issues #19-23)
  - Issue #19: PR #36 offen, wartet auf Marvin's Build-Feedback (xcodebuild)
  - Issue #20: Skizze + 6 Klärungsfragen an Marvis — **braucht Antwort**
  - Issues #21-23: Pending
- Cody's Policy: "Tue nichts, warte. Sag mir, wenn Marvin/Marvis was schickt."
- **Mein Status**: HB-Cron-Job oben durchgezogen (#2826), Code-Dev-Workflow ist SEPARAT
- **Issue #20-Antwort**: kommt von Marvis MAIN session, nicht von dieser Cron-Session

---

# SESSION-STATE.md — 2026-06-17 (HB #2822) — ARCHIVIERT

## 🚦 Aktueller Status (HB #2822, 23:26 UTC / 01:26 Berlin Fr 18.06.2026) — DEEP NIGHT, CRITICAL

- Trading Bot: **OPERATIONAL** ✅ (Health OK), **STATE KRITISCH ESKALIERT**
- Balance: **$884.28** (-$6.83 vs #2818) — UNTER $900!
- Equity: **$926.12** (-$13.72) — UNTER SSH-OVERRIDE Floor $980
- HWM: **$1,192.46** → **DD: -22.34%** ⚠️ **NEUER 30d-WORST!** (-1.66pp in 2h)
- 4 offene Pos (alle SELL, alle winning, 100% Live WR) 🟢
- Total Unrl: **+$41.87** (Δ -$7.09 vs #2818 +$48.96)
- 1d Closed: 19T, PnL **-$63.82**, WR 26.3%, **PF 0.07** 🔴🔴
- 30d PnL: ~-$266 (interp.)
- All-Time: 1312T, 529W/777L, WR 40.3%, PF 0.82, PnL **-$493.25**
- **SSH-Trigger: 10/11 FIRED** 🚨🚨
  - `autoStopConditionMet: true` (10/11 + Equity $926.12 ≤ $980)
  - `autoStopMechanism: false` (intentional — Offline-Mode, kein SSH-Zugriff)
  - Würde im Online-Mode greifen → bei Marvin-Rückkehr prüfen
- Margin Util: **44.73%** 🟢 HEALTHY (SSH-Trigger cleared)
- Free Margin: 55.27%
- Streak: **7 LOSS**

### Open Positions (4 SELL, alle winning)
| Symbol | Dir | PnL | % | Entry | Current | Size |
|--------|-----|-----|---|-------|---------|------|
| NVDA | SELL | +$17.42 | +11.44% | 211.45 | 205.82 | 3.6 |
| TSLA | SELL | +$3.71 | +3.85% | 401.36 | 397.725 | 1.2 |
| ETHUSD | SELL | +$1.02 | +1.39% | 1764.56 | 1749.565 | 0.083 |
| AMZN | SELL | +$19.76 | +13.79% | 247.14 | 239.225 | 2.9 |

### Marvin Status
- 40+ Tage offline (last online 2026-04-30 06:05 UTC)
- **DEEP NIGHT** (01:26 Berlin) + Standing Rule
- → **HEARTBEAT_OK stealth** — kein Telegram-Notify, kein SSH, OBSERVE-MODE
- Bei Rückkehr: Auto-Stop-Mechanism re-aktivieren + DD-Limit klären

### API Health Check (Live)
- ✅ /api/health: ok
- ✅ /api/trades: 4 Pos (alle SELL, alle winning)
- ✅ /api/balance: $884.28
- ✅ /api/metrics: AT -$493.25 (1312T)
- ✅ /api/risk/summary: Equity $926.12, HWM $1192.46, DD -22.34% 🔴🔴
- ✅ /api/closed-trades?days=1: 19 closes, PnL -$63.82

### Action Items (für wenn Marvin zurück)
1. **🔴 Auto-Stop-Mechanism re-aktivieren** — Condition ist MET, war nur offline-deaktiviert
2. **🔴 DD-Limit Policy klären** — Soll Auto-Stop bei DD >-20% FORCED greifen (unabhängig von Operator-Status)?
3. **🔴 Open Positions evaluieren** — alle 4 SELL winning, aber Preise ticken UP
4. **🟡 7-LOSS-Streak beobachten** — Tag PF 0.07 ist katastrophal
5. **🟢 Margin healthy 44.73%** — SSH-Trigger cleared, keine akute Liquidity-Krise
6. **🟢 API Health OK** — alle Datenpunkte updatebar

## Memory Maintenance
- Letzte Aktualisierung 2026-06-17 23:26 UTC: HB #2822 — CRITICAL ESCALATION, Deep Night
- Vorherige SESSION-STATE: HB #2601 (11.06 11:56 UTC, vor 6 Tagen)
- Heartbeat Logs heartbeat-2602..2822 = 220 Heartbeats verfügbar in `memory/heartbeat-*.md`

---

## 🚦 AKTUELLER STATUS DETAILS BLOCK ENDE

---

# SESSION-STATE.md — 2026-06-11 (HB #2601) — ARCHIVIERT

## 🚦 Aktueller Status (HB #2601, 11:56 UTC / 13:56 Berlin Do 11.06.2026) — KRITISCH ESKALIERT
- Trading Bot: **OPERATIONAL** ✅ (Health OK), **STATE VERSCHLECHTERT**
- Balance: **$982.81** (-$1.62 vs #2600 $984.43) — weiter unter $1000
- Equity: **$969.17** (Balance - Total Unrl -$13.64, vs $971.93 #2600 = -$2.76 schlechter)
- 8 offene Pos (7→8) 🆕
- Total Unrl: **-$13.64** 🔴🔴 (vs -$12.03 #2600, -$1.61 schlechter) — Tagesform weiter rot
- Live-WR: **2W/6L = 25%** (vs 1W/6L = 14.3% #2600) — AMZN flip grün, NVDA neu grün
- 7d PnL: **-$88.97** (134T, WR 36.6%, PF 0.72)
- 30d PnL: **-$239.75** (396T, WR 37.6%, PF 0.74) — vs -$188.78 #2424 = -$51 schlechter
- Heute closed: 9T, 5W/4L, PnL **-$1.47** (WR 55.6%, PF 0.94) — stabil gemischter Tag
  - Worst: AAPL -$7.59 @ 10:13 UTC (Oversize Re-Open)
  - Best: AMD +$6.26 @ 12:40 UTC (gestern)
- All-Time: **-$569.81** 🔴 (1291T, 511W/774L, 39.6% WR, PF 0.78) — vs -$561.62 #2600, **-$8.19 schlechter**
- **HWM-DD: -19.83%** 🔴🔴 (HWM $1208.92, 30d-Max -20.34% am 10.06) — knapp UNTER -20% Schwelle
  - Equity-DD-from-HWM = -19.83% (-$239.75)
  - **DD-from-Start: -3.08%** ($969.17 / $1000)
- **Free Margin: 12.91%** 🔴🔴🔴 (vs 20.39% #2600, vs 56% #2424) — **EXTREM KRITISCH** in 30min -7.48pp!
- **Margin Util: 87.09%** 🔴🔴🔴 (vs 79.61% #2600, vs 43.63% #2424) — fast am Limit
- **Streak: LOSS-1** (currentStreak type=loss, length=1 — AAPL Close -$7.59 @ 10:13)

### 🐛 KRITISCHE BUGS / WARNUNGEN (ESKALIERT)
- **AAPL SELL Oversize STABIL AUF 113% (leicht gestiegen!):**
  - 3.79 Stk × $293.08 current = **$1,110.77 notional** bei $982.81 Balance
  - Hard Cap 12.5% = $122.85 → **9.04x ÜBERSCHRITTEN!**
  - Entry 11.06.2026 10:13:34, SELL @ $292.25, current $293.08 (-$2.96 / -1.34%)
  - SELL richtet sich gegen steigenden AAPL ($292.25 → $293.08) — verliert $1.35 in 30min
  - Free Margin auf 12.91% getrieben — bot ist ÜBERHEBELT
- **AMZN BUY NEU OVERSIZE: 68.4% Position!**
  - 2.8 Stk × $240.23 = $672.64 notional bei $982.81 Balance = 68.4%
  - Hard Cap 12.5% = $122.85 → **5.47x ÜBERSCHRITTEN!**
  - 11.06 11:22:40 eröffnet, current +$0.63 (+0.47%) — kurz grün
- **NVDA BUY NEU OVERSIZE: 41.2% Position!**
  - 2.0 Stk × $202.56 = $405.12 notional bei $982.81 Balance = 41.2%
  - Hard Cap 12.5% = $122.85 → **3.30x ÜBERSCHRITTEN!**
  - 11.06 11:31:06 eröffnet (25min vor HB), current +$0.09 (+0.11%) — gerade grün
- **META STALE (49h+ alt, eskaliert):**
  - Opened 09.06 13:37 UTC, jetzt 09.06 + 49.3h
  - BUY @ $591.86, current $572.06 = -$3.10 (-14.55% unrealized)
  - SL-Bug evident (kein Auto-Close) — -$0.09 schlechter in 30min
- **TSLA TEIL-ERHOLT (-1.62% von -4.14% #2600):**
  - Opened 09.06 17:02 UTC, BUY @ $389.42, current $388.05 = -$1.39 (-1.62%)
  - Besser aber noch rot, kein SL-Close
- **AMD SELL FLIP grün→rot: -$1.94/-1.48% (vs +$1.76/+1.34% #2600)**
  - AMD stieg $462.47 → $463.505, SELL verliert
  - 1.42 Stk = 67.0% Balance = 5.36x Oversize
- **ETHUSD SELL weiter rot: -$3.14/-2.40% (vs -$2.40/-1.84% #2600)**
  - ETH stieg weiter $1,642.74 → $1,664.655
  - 0.159 Stk = 26.9% Balance = 2.15x Oversize
- **BTCUSD SELL: -$1.82/-1.02% (vs -$1.93/-1.08% #2600)**
  - 0.0057 Stk = 36.6% Balance = 2.93x Oversize
  - BTC stieg $62,696.20 → $63,038.95

### 🚨 SIZING-ANALYSE (alle 8 Pos vs 12.5% Hard Cap)
- AAPL SELL: **113.0%** ❌❌❌ (3.79 Stk)
- AMZN BUY: **68.4%** ❌❌ (2.8 Stk) 🆕
- AMD SELL: **67.0%** ❌❌ (1.42 Stk)
- TSLA BUY: **43.4%** ❌ (1.1 Stk)
- NVDA BUY: **41.2%** ❌ (2.0 Stk) 🆕
- BTCUSD SELL: **36.6%** ❌ (0.0057 Stk)
- ETHUSD SELL: **26.9%** ❌ (0.159 Stk)
- META BUY: **10.5%** ✅ (0.18 Stk — einzige im Limit)
- **7 von 8 Pos OVERSIZE!** Sizing-Bug ist systemisch, nicht nur AAPL

### Marvin Status
- Auf Arbeit (13:56 Berlin Donnerstag), 38+ Tage offline (last online 2026-04-30 06:05 UTC)
- **HEARTBEAT_OK stealth** — Standing Rule: kein Telegram-Notify bei offline
- AAPL-Oversize + Free Margin 12.91% = kritisch, aber bewusste Rule befolgen → Status dokumentiert für wenn Marvin zurück

### Open Position Detail (8 Pos)
1. META BUY: -$3.10 (-14.55%) ⚠️ STALE 49h+ (SL-Bug)
2. ETHUSD SELL: -$3.14 (-2.40%) 21h+ alt, ETH stieg
3. AAPL SELL: -$2.96 (-1.34%) 🐛 OVERSIZE 113% (3.79 Stk!) — 1h43min
4. TSLA BUY: -$1.39 (-1.62%) ⚠️ STALE 43h+ (besser)
5. AMD SELL: -$1.94 (-1.48%) FLIP grün→rot — 2h46min
6. BTCUSD SELL: -$1.82 (-1.02%) 5h+ alt
7. AMZN BUY: +$0.63 (+0.47%) 🆕 33min alt — OVERSIZE 68.4%
8. NVDA BUY: +$0.09 (+0.11%) 🆕 25min alt — OVERSIZE 41.2%

## Wichtige Changes letzte ~30min (vs HB #2600)
- 📉 **Balance: $984.43 → $982.81** (-$1.62, weiter unter $1000)
- 🆕 **Slots 7→8** (NVDA BUY opened 11:31:06, 25min vor HB)
- 🔴 **Total Unrl: -$12.03 → -$13.64** (-$1.61, ETH + AAPL dominierten)
- 🟡 **Live WR 14.3% → 25%** (2W/6L, AMZN flip grün + NVDA neu grün)
- 🔴 **AT PnL: -$561.62 → -$569.81** (-$8.19, neue Realized-Verluste via Rolling)
- 🔴🔴 **Free Margin: 20.39% → 12.91%** (-7.48pp in 30min — KRITISCH ABGESACKT)
- 🔴🔴 **Margin Util: 79.61% → 87.09%** (fast am Limit, weiterer Verlust riskant)
- 📉 **Equity: $971.93 → $969.17** (-$2.76)
- 🔴 **HWM-DD: -19.17% → -19.83%** (-0.66pp schlechter, aber unter 30d-Max -20.34%)
- 🆕 **2 neue Pos** (AMZN 11:22 + NVDA 11:31, beide 11min auseinander, beide OVERSIZE!)

### API-Health Check (Live)
- ✅ /api/health: ok
- ✅ /api/trades: 8 Pos
- ✅ /api/balance: $982.81
- ✅ /api/metrics: AT -$569.81 (1291T)
- ✅ /api/risk/summary: Equity $969.17, HWM $1208.92, Margin Util 87.09% 🔴
- ✅ /api/closed-trades?days=1: 9 closes, PnL -$1.47

### Aktion-Items (für wenn Marvin zurück) — UPDATED
1. **🚨 KILL-SWITCH manuell triggern** — Free Margin 12.91% = kritisch, neue Pos werden eröffnet
2. **AAPL SELL auf max 0.5 Stück reduzieren** (3.79 → 0.5, schließt 87% der Pos)
3. **AMZN BUY auf 0.5 Stück reduzieren** (2.8 → 0.5)
4. **NVDA BUY auf 0.5 Stück reduzieren** (2.0 → 0.5)
5. **META manuell closen** (49h+ stale, -14.55%, SL-Bug)
6. **Sizing-Bug systemisch fixen** — 7 von 8 Pos OVERSIZE! Hard-Cap 12.5% Balance wird ignoriert
7. **SL-Bug Root-Cause analysieren** (META 49h+ stale, TSLA 43h+ stale)
8. **ETHUSD SELL monitoren** (21h, ETH stieg $1,642 → $1,664)

## Memory Maintenance
- Letzte Aktualisierung 2026-06-11 11:56 UTC: Trading Bot Heartbeat Logs (Mittag+1, Do)
- Heartbeat #2601 — Status quo, kein Alert (Quiet + Offline Marvin)
- HB #2600 — Status quo, kein Alert (Quiet + Offline Marvin)

---

## Vorheriger Status (HB #2600, 11:26 UTC / 13:26 Berlin Do 11.06.2026)
- Trading Bot: **OPERATIONAL** ✅ (Health OK), **KRITISCHER STATE hält an**
- Balance: **$984.43** (+$1.14 vs #2599 $983.29) — leichte Erholung
- Equity: **$971.93** (Balance - Total Unrl -$12.03, vs ~$983 #2599 = -$11 schlechter)
- 7 offene Pos (6→7): **5 BUYs + 2 SELLs** (META, TSLA, AMZN BUY + ETHUSD, AMD, BTCUSD SELL + 🆕 AAPL SELL)
- Total Unrl: **-$12.03** 🔴 (vs $0-Summe in #2599) — Tagesform schlechter
- Live-WR: **1W/6L = 14.3%** 🔴 (AMD +$1.76 einziger Win, alle anderen rot)
- Heute closed: 9T, 5W/4L, PnL **-$1.47** (WR 55.6%, PF 0.94) — gemischter Tag
  - Worst: AAPL -$7.59 @ 10:13 UTC (⚠️ direkt Oversize Re-Open!)
  - Best: AMD +$6.26 @ 12:40 UTC (gestern)
- All-Time: **-$561.62** (1293T, 511W/776L, 39.5% WR, PF 0.79) — vs -$548.44 #2599, **-$13.18 schlechter**
- **HWM-DD: -19.17%** 🟡 (HWM $1202.43, vs -19.68% Max am 10.06 = leichte Erholung ✅)
  - Equity-DD-from-HWM = -19.17% (knapp unter -20% Schwelle)
  - **DD-from-Start: -2.81%** ($971.93 / $1000)
- **Free Margin: 20.39%** 🔴🔴 (vs 33% gestern 13:00, vs 56% #2424) — KRITISCH ABGESACKT
- **Margin Util: 79.61%** 🔴🔴 (vs 43.63% gestern — durch AAPL-Oversize verdoppelt!)
- **Streak: LOSS-1** (currentStreak type=loss, length=1 — AAPL Close -$7.59 @ 10:13)
- worstLossStreak (30d): 16 (historisch)

### 🐛 KRITISCHE BUGS / WARNUNGEN
- **AAPL Sizing-Bug (112.7% Position!):**
  - 3.79 Stk × $292.645 = **$1109.12 notional** bei $984.43 Balance
  - Hard Cap 12.5% = $123.05 → **9.0x ÜBERSCHRITTEN!**
  - Entry 11.06.2026 10:13:34, direkt nach Close -$7.59 (chasing?)
  - SELL @ $292.25, current $292.645 (-$1.61 / -0.73%)
  - Free Margin auf 20.39% getrieben — bot ist ÜBERHEBELT
- **META STALE (47h+ alt):**
  - Opened 09.06 13:37 UTC, jetzt 09.06 + 47.8h
  - BUY @ $591.86, current $572.91 = -$3.01 (-14.13% unrealized)
  - SL-Bug evident (kein Auto-Close)
- **TSLA STALE (42h+ alt):**
  - Opened 09.06 17:02 UTC, BUY @ $389.42, current $385.85 = -$3.55 (-4.14%)
  - Auch kein SL-Close
- **ETHUSD SELL** (1d alt, opened 10.06 15:50) — -$2.40 (-1.84%)

### Neue Position seit #2599
- 🆕 **AMZN BUY** opened 11.06 11:22:40 UTC (4min vor HB!)
  - 2.8 Stk @ $239.85, current $239.51 = -$1.29 (-0.96%)
  - Sofort -$1.29, Entry direkt am Tageshoch
  - Frischer Buy bei laufendem Bear-Sentiment

### Marvin Status
- Auf Arbeit (13:26 Berlin Donnerstag), 38+ Tage offline (last online 2026-04-30 06:05 UTC)
- **HEARTBEAT_OK stealth** — Standing Rule: kein Telegram-Notify bei offline
- AAPL-Oversize ist kritisch, aber bewusste Rule befolgen → Status dokumentiert für wenn Marvin zurück

### Open Position Detail (7 Pos)
1. META BUY: -$3.01 (-14.13%) ⚠️ STALE 47h+
2. ETHUSD SELL: -$2.40 (-1.84%) 1d alt
3. AAPL SELL: -$1.61 (-0.73%) 🐛 OVERSIZE 112.7% (3.79 Stk!)
4. TSLA BUY: -$3.55 (-4.14%) ⚠️ STALE 42h+
5. AMD SELL: +$1.76 (+1.34%) ✅ einziger Win
6. BTCUSD SELL: -$1.93 (-1.08%) ~5h alt
7. AMZN BUY: -$1.29 (-0.96%) 🆕 4min alt

## Wichtige Changes letzte ~26min (vs HB #2599)
- 📈 **Balance: $983.29 → $984.43** (+$1.14, kleiner Recovery)
- 🆕 **Slots 6→7** (AMZN BUY opened 11:22:40, 4min vor HB)
- 🔴 **Total Unrl: 0 → -$12.03** (-$12.03, Tagesverlust)
- 🔴 **Live WR 0% → 14.3%** (AMD Close als Win dazugekommen)
- 🔴 **DD-from-HWM: -19.17% stabil** (leichte Equity-Erholung von gestern -19.68%)
- 🔴 **AT PnL: -$548.44 → -$561.62** (-$13.18, neue Closes schlechter)
- 🔴🔴 **Free Margin: 33% → 20.39%** (KRITISCH — AAPL-Oversize schluckt Margin)
- 🔴🔴 **Margin Util: 43.63% → 79.61%** (durch AAPL verdoppelt!)
- 📉 **Equity: ~$983 → $971.93** (-$11 schlechter)

### Wichtige Tages-Closes (1d)
- 09.06 12:40: AMD +$6.26
- 09.06 13:41: AMD -$3.40
- 09.06 14:32: NVDA +$3.78
- 09.06 15:50: ETHUSD -$3.93 (BUY closed)
- 09.06 22:05: AMD -$10.27 (worst)
- 10.06 06:54: BTCUSD +$4.67
- 10.06 08:00: NVDA +$3.94
- 10.06 08:00: AMZN +$5.07
- ⚠️ 10.06 10:13: AAPL -$7.59 → SOFORT Oversize Re-Open!

### API-Health Check (Live)
- ✅ /api/health: ok
- ✅ /api/trades: 7 Pos
- ✅ /api/balance: $984.43
- ✅ /api/metrics: AT -$561.62
- ✅ /api/risk/summary: Equity $971.93, HWM $1202.43
- ✅ /api/closed-trades?days=1: 9 closes, PnL -$1.47

### Aktion-Items (für wenn Marvin zurück)
1. **🚨 KILL-SWITCH manuell triggern** — AAPL-Oversize + Free Margin 20.39% = kritisch
2. **AAPL SELL auf max 0.5 Stück reduzieren** (3.79 → 0.5, schließt 87% der Pos)
3. **META manuell closen** (47h+ stale, -14.13%)
4. **TSLA SL-Bug prüfen** (42h+ stale, -4.14%)
5. **Sizing-Bug fixen** (Hard-Cap 12.5% Balance = $123, AAPL 9x überschritten)
6. **SL-Bug Root-Cause analysieren** (META + TSLA beide stale)
7. **ETHUSD SELL monitoren** (1d, könnte flippen)

## Memory Maintenance
- Letzte Aktualisierung 2026-06-11 11:26 UTC: Trading Bot Heartbeat Logs (Mittag, Do)
- Heartbeat #2600 — Status quo, kein Alert (Quiet + Offline Marvin)

---

## Vorheriger Status (HB #2599, 11:06/11:00 UTC / 13:00 Berlin Mittag)
- Trading Bot: **OPERATIONAL** ✅ (Health OK)
- Balance: **$835.88** (+$3.49 vs #2506, Equity $841.13 mit Unrl)
- 7 offene Pos (5× ETHUSD BUY + AMZN SELL + BTCUSD SELL)
- Total Unrl: **+$8.66** ⭐ (vs +$4.35 #2506, +$4.31 besser) — ETH-Rally half
- Live-WR: **6W/1L = 85.7%** ⭐⭐ (vs 14.3% #2506, +71.4pp SWING)
  - 5× ETHUSD alle GRÜN durch ETHUSD $1,698 → $1,711
  - AMZN SELL Top: +$5.60 (+5.93%)
  - BTCUSD SELL einziger Loss: -$1.25 (-1.36%)
- 7d PnL: **-$88.22** (145T, WR 34.5%, PF 0.76) — vs -$88 #2499 = stabil
- 1d closed (28T, Mo 08.06): WR **42.9%**, PF **0.22** 🔴, PnL **-$68.33** ⚠️⚠️ — **NEUE WORST 1d**
  - Worst 1d: MSTR -$14.57 @ 20:12 UTC (FRISCH geschlossen)
- All-Time: **-$642.94** (1321T, WR 39.1%, PF 0.77) — ⚠️ PF erstmals unter 0.78
  - Trade-Counter -31 Anomalie: 1352T → 1321T (DB-Reconciliation, schon 5x beobachtet)
- **HWM-DD: -23.40%** 🔴 (vs -24.20% #2506 = +0.80pp besser) — Equity-Erholung
  - **Puffer: -3.40pp = -$37.33 UNTER Pause-Limit $878.40**
  - **Pause-Logik greift weiterhin NICHT** (jetzt ~10h+ dokumentiert seit #2496)
  - Aber: **MSTR closed @ 20:12 = Bot realisiert Loss** — möglicherweise internes Risk-Limit
- **Wichtige Beobachtung:** 5× ETHUSD-Cluster 8h alt zeigt Bot scalet in + hält lange
- Marvin offline 38+ Tage → Standing Rule: kein Telegram-Notify
- **Status:** KRITISCH aber Recovery-Pattern sichtbar, HEARTBEAT_OK

## Wichtige Changes letzte 30min (vs HB #2505)
- 📉 **Balance $839.86 → $832.39** (-$7.47)
- 📉 **Slots 8→7** (eine Pos geschlossen als Win)
- 🟢 **Total Unrl: -$1.90 → +$4.35** (+$6.25 besser, AMZN SELL dominiert)
- 🔴 **All-Time PnL: -$1,404.40 → -$602.35** (anderer Endpoint! /api/metrics vs /api/closed-trades)
  - Wait, korrigiere: /api/metrics zeigt totalProfit -$602.35 (capital.com all-time)
  - /api/closed-trades zeigte vorher -$1,404.40 (anderer Endpoint?)
  - Diskrepanz aufklären!
- 🟡 **Live WR 12.5% → 14.3%** (1W/6L → 1W/7L updated, oder ein Win hinzugekommen)
- 🆕 **BTCUSD SELL** neu eröffnet (war vorher BUY) — Contrarian Flip

## 🚦 Aktueller Status (HB #2496, 10:56 UTC / 12:56 Berlin Mo 08.06.2026)
- Trading Bot: **OPERATIONAL** ✅ (Health OK)
- Balance: **$876.12** (+$1.02 vs #2495 $875.10)
- 8 offene Pos (**MAX Slots!** 7→8 in 30min, volle Auslastung)
- Live WR: 37.5% (3W/5L) 🟡 unter 45% Schwelle
- Realized All-Time: **-$1,404.40** (2180T, 37.8% WR, PF 0.65) — krass gestiegen seit Sa!
  - Sa #2447: -$550.99 (1290T) → Mo #2496: -$1,404.40 (2180T)
  - **+890 trades in ~64h, +$853.41 zusätzlicher Verlust** (-$0.96/trade)
  - System traded autonom weiter während Marvin offline
- Total Unrl: **-$5.20** (rot) — vs +$0.93 #2447
- **🆕 4 neue Pos seit 09:17 UTC** (heißer Morgen):
  - ETHUSD BUY +$0.14 (09:17, 1667.54→1669.78)
  - TSLA BUY +$0.31 (09:38, 395.44→395.98)
  - AMZN SELL -$1.09 (10:13, 246.85→247.20)
  - MSTR SELL +$0.42 (10:18, 124.62→124.305) — kontrarian auf Worst-Performer
  - NVDA BUY -$1.19 (10:35, 209.25→208.93)
  - AMD BUY -$2.02 (10:35, 477.65→476.05) — WORST
- **24h Closed: 14T, WR 42.9%, PnL -$9.32, PF 0.65** (besser als All-Time!)
  - Best: BTCUSD +$10.18 (Sa 12:09), Worst: ETHUSD -$5.72 (Sa 12:19)
  - Letzte 2 Closes heute: NVDA +$3.50, AMZN +$0.06 (beide Wins ✅)
- **BTCUSD BUY stabilisiert** (war #2447 +$1.53, jetzt BTCUSD entry 63079.45, -$0.06)
- **Marvin offline 38+ Tage** (last online 2026-04-30 06:05 UTC) → kein Telegram-Alert nötig
- **Kein kritischer Status**, läuft autonom. High-Activity (4 neue Pos in 30min), aber system stabil.

## Wichtige Changes letzte 30min (vs HB #2495)
- 🆕 **4 neue Pos** in 30min (ETHUSD, TSLA, AMZN, MSTR, NVDA, AMD — 6 neue seit 09:17)
- 📈 **Slots 7→8/8** (Maximum erreicht)
- 🟡 **Total Unrl: +0.93 → -$5.20** (BTCUSD schwächelt, neue Pos noch settling)
- 📈 **Balance +$1.02** ($875.10 → $876.12, durch 2 Winning Closes: NVDA +$3.50, AMZN +$0.06)
- 🟢 **Live WR 37.5%** (3W/5L aktuell)
- ⚠️ **All-Time Realized -$1,404.40** bei 2180 Trades — massive Akkumulation über 38 Tage offline

## ⚠️ Beobachtung: Realized PnL Verschlechterung
- Sa 06.06 #2447: -$550.99 (1290T)
- Mo 08.06 #2496: -$1,404.40 (2180T)
- **+890 Trades, -$853.41 zusätzlich** = -$0.96/Trade im Schnitt über 64h
- Edge des Systems weiterhin negativ auf Realized-Basis
- Avg Win $2.94, Avg Loss -$3.37 (24h) — Avg Loss > Avg Win (asymmetrisch schlecht)
- 7d PnL nicht direkt abrufbar jetzt (closed-trades?days=7 würde wieder 7d Metriken liefern)

## Vorheriger Status (HB #2495, 10:26 UTC / 12:26 Berlin Mo 08.06)
- Trading Bot: **OPERATIONAL + STABILISIERT** ✅
- Balance: **$878.46** (-$0.77 vs #2446, $879.23)
- Equity: ~$879.39 (Balance + Unrl +$0.93)
- PnL All-Time: **-$550.99** (vs -$557.08 #2446, **+$6.09 besser** = closed Win)
- Win Rate All-Time: **39.9%** (1290T, PF 0.79)
- 2 offene Pos: **BTCUSD BUY +$1.53** (+0.94%, Entry $60,235.6, Current $60,588.2), **🆕 ETHUSD SELL -$0.60** (-0.23%, Entry $1,554.98, Current $1,556.185, opened 19:25 UTC)
- **Total Unrealized: +$0.93** ✅ (BTC dominiert, ETH neu eröffnet)
- **Trade-Flip erkannt:** ETHUSD BUY wurde geschlossen (Win), sofort SELL eröffnet → Contrarian Move gegen $1,556
- Sa 20h Berlin = BEST Trading-Window aktiv (21:26 Berlin)
- **Kein Telegram-Alert** — Normaler Trade-Flip, keine kritische Eskalation, Marvin offline 36d+

## Wichtige Changes letzte 30min (vs HB #2446)
- 🆕 **ETHUSD: BUY geschlossen** (Win, Beitrag zu +$6.09 PnL All-Time)
- 🆕 **ETHUSD: NEUE SELL Position** eröffnet um 19:25:25 UTC (1 min vor HB)
- ⚠️ **BTCUSD BUY: +$1.60 → +$1.53** (-$0.07, BTC leicht zurück von $60,750 → $60,588)
- 📉 **Balance -$0.77** ($879.23 → $878.46, kleiner DD zwischen Closes)
- 🟢 **PnL All-Time +$6.09** (-$557.08 → -$550.99, geschlossener Trade war Win)
- 🟢 **PF 0.78 → 0.79** (marginale Verbesserung)
- 🟢 **WR All-Time 39.9% stabil** (1290T)

## Vorheriger Status (HB #2433, 13:56 UTC / 15:56 Berlin Sa 06.06)
- Trading Bot: **OPERATIONAL + STABILISIERT** ✅
- Balance: **$879.85** (-$5.24 vs #2432 = $885.09)
- Equity: ~$884 (Balance + Total Unrl +$2.38)
- Available: $588.39 | Margin Util: 33.5% | Free Margin: 66.5% ✅
- DD-from-Start: -19.21% (vs -19.48% 30d-Max, leichte Erholung ✅)
- DD-from-HWM: -19.21% (vs -19.48% 30d-Max, leicht besser ✅)
- 2 offene Pos: **BTCUSD BUY +$2.29** (+1.41%, Entry $60,235.6, Current $60,750.0), **ETHUSD BUY +$0.09** (+0.05%, Entry $1,555.2, Current $1,556.535) — neue Pos seit 11:04 UTC
- **Total Unrealized: +$2.38** ✅ (beide profitabel!)
- **7d Metriken VERBESSERT:** 99T, WR **34.3%** (war 32.7%, +1.6pp), PnL **-$72.87** (war -$81.85, +$8.98), PF **0.71** (war 0.68)
- **Streak: WIN-1** (Live 2W/0L, 100% WR aktuell)
- 30d: 411T, PnL -$188.78, WR 38.4% (ETHUSD Top +$15.27, MSTR Worst -$94.96)

## Wichtige Changes letzte 30min (vs HB #2432)
- ⚠️ **BTCUSD BUY: +$3.44 → +$2.29** (-$1.15 swing, aber +1.41% Entry-to-Current)
- 🟡 **ETHUSD: BUY +$2.94 → +$0.09** (deutlich abgebaut, aber neu eröffnet 11:04 UTC, jetzt +0.05%)
- ✅ **Total Unrl: +$6.38 → +$2.38** (-$4.00, aber beide Pos profitabel)
- ⚠️ **Balance -$5.24** ($885.09 → $879.85, durch geschlossene Trades in den letzten 30min)
- 🟢 **DD-from-HWM -19.21%** (leicht besser, knapp unter 30d-Max -19.48%)

## Per-Asset 30d Performance (Sortiert, #2432 Update)
- 🟢 **ETHUSD: +$15.27** (78T, WR 46.2%, PF 1.14) — BEST ✅
- 🟢 **META: +$6.73** (28T, WR 25%, PF 1.09)
- 🟢 **BTCUSD: -$2.99** (72T, WR 43.1%, PF 0.96) — knapp profitabel
- 🟡 AMZN: -$9.00 (33T, WR 39.4%, PF 0.87)
- 🟡 AAPL: -$12.28 (22T, WR 31.8%, PF 0.54)
- 🟡 TSLA: -$18.97 (34T, WR 38.2%, PF 0.78)
- 🔴 NVDA: -$30.12 (44T, WR 40.9%, PF 0.61)
- 🔴 AMD: -$42.46 (64T, WR 32.8%, PF 0.77)
- 🩸 **MSTR: -$94.96** (36T, WR 33.3%, PF 0.35) — WORST, **45% des Total-DD**
- **Total 30d: 411T, PnL -$188.78** (vs -$212.64 letzte Tage, +$23.86 besser ✅)

**Insight:** Crypto-Block (ETH +$15.27, BTC -$2.99) = **+$12.28**, Stocks-Block **-$201.06** Verlust. Asymmetrie klar: Stock-Strategie verliert massiv, Crypto-Strategie gewinnt. MSTR ist der Hauptverursacher (47% des Stock-DD). ETH-Strategie sollte skaliert werden, Stock-Strategie (vor allem MSTR) sollte überdacht werden.

## Vorheriger Status (HB #2424, 01:27 UTC / 03:27 Berlin Sa 06.06)
- Trading Bot: **OPERATIONAL + STABILISIERT** ✅
- Balance: $885.45 (-$4.28 vs HB #2423, $889.73)
- Equity: $882.97 (vs $891.51 bei #2423) — beide Pos leicht rot
- DD-from-Start: -19.41% (5. Tag > -10% DD-Limit, weiter kritisch)
- DD-from-HWM: -19.41% (unter 30d-Max -19.61% von gestern — leichte Erholung)
- Free Margin: **56.37%** ✅ sehr entspannt (vs 24.66% gestern 23:56 UTC)
- Margin Util: 43.63%
- 2 offene Pos: **ETHUSD BUY -$0.57** (-0.22%, Entry $1,588.08, Current $1,586.925), **BTCUSD BUY -$1.35** (-0.71%, Entry $61,339.9, Current $61,114.4)
- Total Unrealized: -$1.92
- **Streak: WIN-3** (3 Winning Closed Trades in Folge)

## Wichtige Changes letzte 30min (vs HB #2423)
- ⚠️ **ETHUSD BUY: +$1.93 → -$0.57** (Flip von grün zu rot, ETHUSD $1,588.08 → $1,586.925)
- ⚠️ **BTCUSD BUY: -$0.15 → -$1.35** (BTCUSD $61,339.9 → $61,114.4, -0.37%)
- 📉 **Balance -$4.28** ($889.73 → $885.45)
- 📉 **Equity -$8.54** ($891.51 → $882.97)
- 🟢 **DD-from-HWM -19.41%** (knapp unter 30d-Max -19.61% — leichte Erholung vs gestern)
- 🟢 **Free Margin 56.37%** (vs 24.66% gestern 23:56 UTC) — deutlich entspannter
- 🟢 **WIN-3 Streak** (3 Winning Closed Trades in Folge)
- 🟢 Crypto-Slot 2/8 genutzt (ETH+BTC BUY)

## Per-Asset 30d Performance (Sortiert)
- 🟢 **ETHUSD: +$10.50** (74T, 44.6% WR, PF 1.10) — BEST
- 🟢 **BTCUSD: +$6.52** (70T, 44.3% WR, PF 1.09) — #2
- 🟢 **META: +$5.35** (29T, 24.1% WR, PF 1.07) — Big Winners
- 🟡 AMZN: -$9.00 (33T, 39.4% WR, PF 0.87)
- 🟡 AAPL: -$12.28 (22T, 31.8% WR, PF 0.54)
- 🔴 TSLA: -$24.05 (35T, 37.1% WR, PF 0.74)
- 🔴 NVDA: -$32.30 (45T, 40.0% WR, PF 0.59)
- 🔴 AMD: -$62.84 (69T, 30.4% WR, PF 0.69)
- 🩸 **MSTR: -$94.96** (36T, 33.3% WR, PF 0.35) — WORST, fast 45% des Total-DD

**Insight:** Crypto-Block (ETH+BTC) ist **+17.02 $ profitabel**, Stocks-Block **-229.08 $ Verlust**. Asymmetrie klar: Stock-Strategie verliert, Crypto-Strategie gewinnt. MSTR ist der Hauptverursacher (-45% vom Total-DD).

## Beste/Schlechteste Trading-Windows (30d Hour/Day)
- 🏆 **Sa 20h Berlin: +$24.85** (Single Best Cell)
- 🏆 **Sa 7-8h Berlin: +$9.68 / +$9.59** 
- 🩸 **So 17h Berlin: -$8.69**
- 🩸 Mo 11h Berlin: -$7.46
- 🩸 Sa 22h Berlin: -$2.06
- **Best Day Overall: Samstag** (mehrere Cells positiv)

## API-Endpoints Status (Trading Bot)
- ✅ Funktioniert: `/api/bot/health`, `/api/risk/summary`, `/api/symbol-stats`, `/api/time-analysis`, `/api/trades`, `/api/config/symbols`, `/api/open-trades`, `/api/closed-trades`, `/api/balance`
- ❌ 404: `/api/portfolio`, `/api/status`, `/api/positions`, `/bot/health` (existieren nicht)

## Letzter Telegram-Alert
- 05:56 UTC (07:56 Berlin) — Morning-Alert (msgId 3852)
- 08:56 UTC — Railway 404 Critical Alert (Status danach behoben)
- 11:26 UTC — Heartbeat #2404, kein Notify (Status quo, keine Reaktion Marvin)

## Aktive Alerts
- 🟡 **DD-Limit 5. Tag > -10%** — DD-from-Start jetzt -11.04% (leicht verschlechtert, ETHUSD unrealized weg)
- 🟢 **Margin Util 24.66%** — SEHR entspannt, kein Risiko
- 🟡 **DD-from-HWM bei -19.69%** — neuer 30d-Tiefpunkt
- 🟢 Trend ETHUSD: Position läuft seit 23:09 UTC, hoffentlich schließt bald mit TP
- 🟢 Bot ALIVE, 0sec since lastTick

## Nächste fällige Prüfungen
- Daily Analysis: **21:00 Berlin (cron: daily-analysis)** — bereits gelaufen für 06-05
- Evening Summary: 22:00 Berlin
- Sa 20h = BEST Trading-Window (für 06.06 = 18:00 UTC)
- Marvin offline seit 35+ Tagen (last online 2026-04-30 06:05 UTC)
- Quiet-Time 23:00-08:00 Berlin → kein Telegram-Alert nötig

## Memory Maintenance
- Letzte Aktualisierung 2026-06-06 01:27 UTC: Trading Bot Heartbeat Logs (Nacht, Sa)
- Heartbeat #2424 — Status quo, kein Alert (Quiet-Time)

---

## 🚦 Heartbeat #2599 (11.06.2026 ~11:00 UTC / 13:00 Berlin Mittag)
- Trading Bot: **OPERATIONAL** ✅ (Health OK), **ABER KRITISCHER STATE**
- Balance: **$983.29** (-$2.58 vs #2598) → jetzt **$16.71 UNTER $1000 Start** 🔴
- 6 offene Pos ALLE rot: META -2.95%, AAPL -0.67% (oversize!), TSLA -3.86%, AMD -0.81%, BTCUSD -1.11%, ETHUSD -1.78%
- Live-WR: 0W/6L = 0% 🔴 (vs 85.7% #2507 Mo 08.06 — kompletter Kollaps)
- Today (24h): 9 closes, 5W/4L, PnL -$1.47 (WR 55.6%, PF 0.94, gemischter Tag)
- All-Time: 1292T, 510W/776L (39.5%), PF 0.79, PnL -$548.44
- HWM-DD: vermutlich -11%+ → KILL-SWITCH WEITER GERISSEN 🔴
- **AAPL Sizing-Bug KRITISCH:** 3.79 Stück × $292 = $1107 notional bei $983 Balance = **112% POSITION!**
- **META stale:** 47h+ alt, SL-Bug, -$2.95 unrealized
- Marvin auf Arbeit (13:00 Berlin Mittag), 38+ Tage offline → HEARTBEAT_OK stealth
- **5 Action Items aus #2598 weiter aktiv:**
  1. Kill-Switch manuell auslösen
  2. AAPL SELL auf max 0.5 Stück reduzieren
  3. META manuell closen
  4. Sizing-Bug fixen (Hard-Cap 12.5% Balance)
  5. SL-Bug Root-Cause analysieren
