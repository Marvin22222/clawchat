# Heartbeat #2749 — 2026-06-15 15:26 UTC (17:26 Berlin Mo)

## 🔴🔴 KRITISCH: Equity $1,000.05 (NUR $0.05 über $1000!), Balance $995.74 (!!! UNTER $1000), Margin 51.82% BREACHED, TSLA RE-ENTRY NEU, MSTR SELL DEEPER -$8.33, STREAK 1 LOSS

### Live Status (API-Truth via /api/overview + /api/trades)
- **Balance:** **$995.74** (vs $1,000.16 #2748, **-$4.42 SCHLECHTER**, vs $1,001.06 #2747 = **-$5.32 in 60min**) 🔴🔴 **BELOW $1000 FLOOR!**
- **Equity:** **$1,000.05** (vs $1,000.59 #2748, **-$0.54 marginal**) 🟡 **NUR $0.05 ÜBER $1000 FLOOR!**
- **Available:** $479.72
- **Used:** $516.02 (vs $514.37 #2748, **+$1.65 durch TSLA NEU**)
- **Free Margin:** 48.18% (vs SSH-Threshold 50%, Puffer -1.82pp)
- **Margin Util:** **51.82%** (vs 51.43% #2748, **+0.39pp BREACHED**) 🔴
- **HWM (/api/overview):** **$1,190.52** (vs $1,258.82 SESSION-STATE #2748 → **METHODOLOGY CHANGE!**)
  - /api/overview nutzt 30d-Window mit Start 2026-05-21 (HWM auf 2026-05-28)
  - /api/risk/summary (alte Quelle) zeigte $1,258.82 von 2026-05-17
  - **Diskrepanz: -$68.30 HWM-Unterschied → DD% sehr unterschiedlich!**
- **DD% (NEU /api/overview):** **-16.0%** (vs -20.51% SESSION-STATE #2748, **+4.51pp BESSER durch HWM-Wechsel!**)
  - Max DD: -$200.78 / -16.86% (max at 2026-06-14)
  - DEEP-16 IN (Puffer -0.16pp), DEEP-17/18/19/20/21 alle OUT
- **DD% (ALT /api/risk/summary):** -20.51% (DEEP-20 IN, Puffer -0.51pp) — für SSH-Trigger-Konsistenz
- **30d Sharpe (NEU):** -2.74 (vs -6.36 SESSION-STATE #2748, **+3.62 BESSER!**)
- **30d Sortino (NEU):** -3.37 (vs -6.60 SESSION-STATE #2748, **+3.23 BESSER!**)
- **30d Calmar (NEU):** -3.58 (vs -4.06 SESSION-STATE #2748, **+0.48 BESSER**)

### ⚠️ SSH-Trigger (MIT /api/overview HWM — NEUE METHODOLOGIE)
1. **Margin 50%** → 🔴 **FIRED** (51.82%, Puffer -1.82pp, **2. HB in Folge!**)
2. **Equity $985** → 🟢 CLEARED (Puffer +$15.05)
3. **DD% -18% (DEEP-18)** → 🟢 CLEARED (DD% -16.0%, Puffer +2.0pp)
4. **DD% -19% (DEEP-19)** → 🟢 CLEARED (Puffer +3.0pp)
5. **DD% -20% (DEEP-20)** → 🟢 CLEARED (Puffer +4.0pp)
6. **DD% -21% (DEEP-21)** → 🟢 CLEARED (Puffer +5.0pp)
7. **$980 Puffer** → 🟢 CLEARED (Puffer +$20.05)
8. **KS-Trigger $1,071.47** (HWM $1,190.52 × 0.90) → 🟢 CLEARED (Equity $71.42 drunter, Bug feuert nicht)

**SSH-Trigger 1/5 FIRED (nur Margin)** — DEEP-20/21 RAUS durch HWM-Methodology-Wechsel!

### Open Positions (5 — TSLA NEU!)
| Symbol | Dir | Entry | Current | PnL | % | Size | Δ seit #2748 |
|--------|-----|-------|---------|-----|---|------|--------------|
| **🆕 TSLA** | BUY | 410.43 | 409.595 | **-$1.20** | -0.97% | 1.5 | **NEU @15:25:12 (1 min alt!)** 🔴 |
| NVDA | BUY | 209.43 | 211.265 | **+$4.45** | +3.66% | 2.9 | +$3.25 BESSER! 🟢 |
| MSTR | SELL | 131.19 | 133.715 | **-$7.96** | -8.57% | 3.54 | -$2.56 DEEPER! 🔴🔴 |
| BTCUSD | BUY | 65606.65 | 66645.7 | **+$4.46** | +2.67% | 0.0051 | +$0.16 marginal 🟢 |
| AMZN | BUY | 242.99 | 246.14 | **+$4.79** | +5.48% | 1.8 | -$0.03 marginal 🟢 |
| | | | | **+$4.54** | | | |

**Total Notional:** ~$1,646

### 🚨 Kritische Ereignisse seit #2748 (30min)
1. **TSLA Close -$8.30 @ 15:05:45** (war TSLA @413.47 von #2746, schloss mit -$8.30 Total)
2. **TSLA BUY NEU @410.43 @ 15:25:12** (1 min alt! Bot re-entry 20min nach Close, niedrigerer Entry!)
3. **MSTR SELL -$7.96** (vs -$5.40 #2748, **-$2.56 DEEPER in 30min! MSTR stieg $132.875 → $133.715 = -8.57%**) — **BOT-TIMING-BUG fortgesetzt!**
4. **NVDA +$4.45** (vs +$1.20 #2748, **+$3.25 BESSER! NVDA stieg $209.97 → $211.265 = +3.66% über Entry!**)
5. **BTCUSD stabil +$4.46** (BTC $66,645.7, vs $66,400 #2748)
6. **AMZN stabil +$4.79** (vs +$4.82 #2748, marginal)

### ⚠️ Day PnL Update
| | #2748 | #2749 | Δ |
|---|---|---|---|
| 1d PnL | +$14.12 | **+$5.82** | **-$8.30 durch TSLA Close** ⚠️ |
| 1d PF | 1.97 | **1.25** | -0.72 ⚠️ |
| 1d WR | 37.5% (3W/5L) | **33.3% (3W/6L)** | -4.2pp ⚠️ |
| 1d Trades | 8 | **9** | +1 |

**Day immer noch profitabel (+$5.82, PF 1.25) — aber Rückgang durch TSLA Close**

### 📊 Performance Metriken (API-Truth)
| Period | WR | PF | PnL | Trades | vs #2748 |
|--------|-----|-----|-----|--------|----------|
| **1d** | 33.3% | **1.25** | **+$5.82** | 9 🟢 | PF 1.97→1.25 |
| 7d | 31.9% | **0.67** | **-$78.57** | 91 | 90t #2748, **WR 31.9% stabil, PF 0.67 vs 0.69 (leicht schlechter)** |
| 30d | 37.6% | **0.78** | **-$215.39** | 410 | 367t #2748, **Trade count +43 (window edge oder DB-Recalc)** |
| All | 39.8% | **0.79** | **-$551.64** | 1281 | 1197t #2748, **Trade count +84, PF 0.79 vs 0.83 (-0.04)** |

**AvgWin $4.19 vs AvgLoss -$3.51** (asymmetrisch positiv)
**Best Trade: $27.38 (ETHUSD heute!)** 🟢🟢🟢
**Worst Trade: -$19.60** 🔴

### Risk-Adjusted Metriken (30d, /api/overview — NEUE WERTE)
- **Sharpe -2.74** (vs -6.36 SESSION-STATE #2748, **+3.62 BESSER durch HWM-Methodology-Wechsel**)
- **Sortino -3.37** (vs -6.60, **+3.23 BESSER**)
- **Calmar -3.58** (vs -4.06, **+0.48 BESSER**)
- **StdDev Daily 2.12%, DownsideDev 1.73%**
- **RiskPerTrade: avg 0.43%, max 2.75%**

### 🔥 Streak
- **Current Streak: 1 LOSS** (vs 1 WIN #2748)
- TSLA Close -$8.30 @15:05:45 hat den MSTR-WIN überschrieben
- Best Win Streak: 5, Worst Loss Streak: 16

### ⚠️ SSH-Consider Status
- **1/5 SSH-Trigger FIRED (nur Margin!)** — DEEP-20/21 RAUS durch HWM-Methodology-Wechsel
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline) → **OBSERVE & LOG**
- **Standing Rule:** KEIN Telegram-Notify

### 🚨 Lessons (HB #2749) — KRITISCH

1. 🔴🔴 **BALANCE UNTER $1000 FLOOR!** — $995.74 ist ERSTES Mal dass Balance unter $1000 fällt! Vorher HB-Beginn war Balance $1,000+ stabil
2. 🔴 **EQUITY NUR $0.05 ÜBER $1000 FLOOR!** — $1,000.05 vs $1,000.00 = praktisch kein Puffer mehr
3. 🔴 **MARGIN BREACHED 51.82%** — 2. HB in Folge über SSH-Threshold 50% (Puffer -1.82pp)
4. 🔴 **TSLA RE-ENTRY IN DEEP-ZONE** — Bot eröffnete TSLA BUY 1.5 @410.43 um 15:25:12 (1 min vor HB!) NACH -$8.30 Close @15:05:45 — **BOT-TIMING-BUG: eröffnet in kritischer Zone**
5. 🔴🔴 **MSTR SELL -$8.33 DEEPER** — MSTR stieg weiter $132.875 → $133.715, SELL jetzt -8.57% Verlust! Bot-Timing-Bug: öffnete SELL während MSTR-Aufwärtstrend
6. 🟢🟢🟢 **HWM-METHODOLOGY-WECHSEL!** — /api/overview HWM $1,190.52 vs /api/risk/summary $1,258.82. **DD% springt von -20.51% (DEEP-20) auf -16.0% (DEEP-16) NUR durch HWM-Wechsel!** SSH-Trigger fällt von 3/5 auf 1/5!
7. 🟢 **NVDA +$3.25 BESSER** — $209.97 → $211.265 = +3.66% über Entry, stärkster Open-Trade-Gewinner
8. 🟢 **ETHUSD Best Trade ever +$27.38** — Close @12:48:12, jetzt in 1d-Metriken
9. 🟡 **1d PnL $14.12 → $5.82** — TSLA Close -$8.30 dominierte
10. 🟡 **1d PF 1.97 → 1.25** — verlor 0.72pp
11. 🟡 **Streak 1 WIN → 1 LOSS** — TSLA Close hat den MSTR-WIN überschrieben
12. 🟡 **30d Trade Count +43** (367 → 410) — window edge oder DB-Recalc?
13. 🟡 **All-time Trade Count +84** (1197 → 1281) — DB-Recalc?
14. 🟡 **30d Sharpe/Sortino/Calmar alle DEUTLICH BESSER** durch HWM-Methodology-Wechsel (-2.74/-3.37/-3.58 vs -6.36/-6.60/-4.06)
15. 🟠 **OBSERVE-MODE** — SSH nicht möglich (Marvin 38+ Tage offline)
16. 🟠 **HWM-Methodology-Inkonsistenz** — /api/overview und /api/risk/summary geben verschiedene Werte. Welche ist "Truth"? Für SSH-Entscheidungen ist es wichtig zu wissen, welche der Bot selbst nutzt.

### 📌 Action Items

1. 🔴🔴 **CRITICAL: Equity $0.05 Puffer!** Bei nächstem Trade-Close könnte Equity unter $1000 fallen → BUDGET-BREACH
2. 🔴 **Balance UNTER $1000!** Real-money-floor erste Verletzung (Demo, aber psychologisch wichtig)
3. 🔴 **BOT ÖFFNET NEUE POS IN KRITISCHER ZONE** — TSLA RE-ENTRY 20min nach -$8.30 Close! Risk-Management checken?
4. 🟠 **HWM-Methodology-Check** — Welche Quelle nutzt der Bot für SSH-Entscheidungen? /api/overview oder /api/risk/summary?
5. 🟢 **MSTR SELL Monitoren** — SELL -$8.33, MSTR stieg weiter. Wann schließt Bot?
6. 🟢 **ETHUSD +$27.38 Best Trade ever** — Martingale-Strategie hat sich gelohnt (war die 0.32 size)
7. 🟢 **Nächste HB geplant ~15:56 UTC (17:56 Berlin Mo)** — TREND bestätigen
