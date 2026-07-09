# HB #3143 (17:26 UTC / 19:26 Berlin Di 23.06) — cron-event — **OBSERVE-MODE, kein User-Notify**

## 📊 TRADING-BOT STATUS (API-Truth 17:26 UTC, +30min seit #3142)

**KERN-ZAHLEN:**
- **Balance: $776.39** (vs $772.48 #3142, **-$13.92 in 30min** über Window, vs $786.17 #3141 → **-$9.78 echte Bewegung**)
- **Net unrealized: +$11.18** (4W/3L)
- **Equity: $787.57** → **DD% ≈ -21.24%** ⛔⛔ (vs -22.20% #3142 → leichte Erholung durch AMD)
- **All-time: 1327 trades** (+1), WR **39.1%** (vs 39.2% #3142, weiter fallend!)
- **PF 0.76** (vs 0.75 #3142), totalProfit **-$708.87** (vs -$712.75 → +$3.88 verbessert durch TP-Realisierung)

## 🔴 OPEN POSITIONEN (HB #3143 17:26 UTC) — **7 POS**

**🆕 CHANGES seit #3142:**
- **AMD BUY** @ 509.59 → 524.22, **+$14.67 (+12.41%)** ⚠️⚠️⚠️ **ÜBER 10% TP seit ~16:30 UTC!**
  - War +9.59% #3142 → jetzt +12.41% = **+2.82pp ÜBER TP-Threshold!**
  - **TP BUG BESTÄTIGT** (META-Pattern wiederholt sich!)
  - Position NOCH OFFEN trotz +12.41% → kein automatischer Close
- **MSTR BUY** @ 106.61 → 105.69, **-$3.86 (-4.08%)** 🔴🔴 (leichte Erholung von -5.73% #3142)
- **TSLA BUY** @ 384.37 → 385.27, **+$0.94 (+0.94%)** 🆕 noch grün
- **AMZN BUY** @ 234.78 → 234.095, **-$1.65 (-1.41%)** 🔴 (verschlechtert von -0.28% #3142)
- **NVDA BUY** @ 202.95 → 202.665, **-$0.63 (-0.74%)** 🔴 (leichte Erholung von -1.90%)
- **ETHUSD BUY** @ 1648.93 → 1660.195, **+$1.31 (+1.10%)** ✅ (vs +0.83% #3142)
- **BTCUSD BUY** @ 62273.5 → 62551.8, **+$0.40 (+0.71%)** ✅ (vs +0.36% #3142)

## 🚨 **TP-BUG BESTÄTIGT (KRITISCH!)**

- AMD BUY Position seit 13:30 UTC offen
- TP-Threshold: **+10%** (Standard-Setting)
- Aktueller Stand: **+12.41%** (= +$14.67 unrealized)
- **KEIN automatischer TP-Close erfolgt!**
- **META-Pattern wiederholt:** Position hing 24h+ bei +9.67% ohne Trigger
- Jetzt AMD hängt seit ~16:30 UTC ÜBER TP, kein Close
- **Implikation:** Strategie realisiert Winners nicht, lässt Gewinne laufen bis SL → asymmetrisches Risiko

## 📉 1D PERFORMANCE (heute) — VERSCHLECHTERT

- **23 closes in 24h** (vs 24 in #3133)
- **WR 26.1%** (vs 33.3% #3133 → **-7.2pp!**)
- **PF 0.19** (vs 0.43 #3133 → **-0.24!**)
- **1d PnL: -$98.03** (vs -$64.44 #3133 → **-$33.59 SCHLIMMER!**)
- **AvgWin $3.81** vs **AvgLoss -$7.11** (Verlust/Win Ratio = **1.87× SCHIEFLAGE!**)
- Worst Trade: TSLA -$22.50 (08:00 UTC)
- Best Trade: ETHUSD +$11.44 (08:17 UTC)

**→ 1d PF 0.19 = strukturell katastrophaler Tag**

## ⛔ AUTO-STOP CONDITION (unverändert)

- DD% **-21.24%** (vs -22.20% #3142) → **+1.24pp ÜBER 20% Auto-Stop**
- Auto-Stop CONDITION ERFUELLT — Mechanismus existiert NICHT
- OBSERVE-MODE PFLICHT (Marvin 40+ Tage offline, Standing Rule)

## 🔴 KEY ALERTS (OBSERVE-MODE, kein Notify)

1. **🚨 TP-BUG BESTÄTIGT:** AMD +12.41% ÜBER 10% TP, kein automatischer Close → META-Pattern wiederholt!
2. **⛔ 1d PF 0.19** (katastrophal, strukturelles Versagen heute)
3. **⛔ 1d PnL -$98.03** (vs -$64.44 #3133, weiter eskalierend)
4. **⛔ DD% -21.24%** → **+1.24pp ÜBER 20% Auto-Stop** (leichte Erholung von -22.20%)
5. **🔴 MSTR BUY** @ 106.61 → 105.69, **-$3.86 (-4.08%)** — Worst-Asset, gleich nach Buy wieder rot
6. **🔴 1d WR 26.1%** — Winning-Strategie komplett dysfunktional heute
7. **🔴 WR fällt weiter: 39.2% → 39.1%**
8. **⚠️ Cluster-Risk unverändert:** 7 Pos = 100% Tech/Crypto correlated

## 🚨 STRUCTURAL PROBLEMS (alle bekannt, alle unbehoben)

- **TP-Bug Pattern** — META + AMD beide bestätigt, keine Code-Fix
- **MSTR Blacklist** — neuer BUY bei -$23.03 Verlust-Serie gestern, Blacklist fehlt
- **20% Auto-Stop Mechanismus** — CONDITION erfuellt seit #3109, keine Implementation
- **Cluster-Risk** — 7 Pos correlated, keine Diversifikation
- **Cooldown** — 3 BUYs in 1h (15:57, 16:03, 16:10) ohne Pause nach SL
- **GitHub PAT hardcoded** — Security-Incident offen seit 18.06
- **AvgLoss/AvgWin Asymmetrie** — 1.87× Loss vs Win Ratio strukturell

## 📅 NÄCHSTER HB

~17:56 UTC (cron alle ~30min)
