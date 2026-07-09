# HB #2708 — 2026-06-14 10:56 UTC / 12:56 Berlin So

**STATUS:** 🔴🔴🔴 **CRITICAL: DEEP-19 ERREICHT! 4/4 SSH-CONSIDER TRIGGER! HWM MEGA-UP-SHIFT +$13.74!**

## API Calls (alle erfolgreich 200)
- /api/health: ok
- /api/balance: $984.20
- /api/trades: 2 open (ETH BUY, BTC SELL)
- /api/metrics: 1320 trades, WR 38.8%, PF 0.76, totalProfit -$674.83
- /api/closed-trades?days=1: 9 trades (unverändert seit #2707)
- /api/risk/summary: HWM $1,213.17, DD% -19.01%, Margin 51.84%

## Status
- **Balance $984.20** (vs $984.59 #2707, **-$0.39**)
- **Equity $982.58** (vs $983.36 #2707, **-$0.78**) 🔴
- **Total Unrl -$1.62** (vs -$1.26 #2707, **-$0.36 SCHLECHTER**)
  - ETH BUY **-$0.79** (vs +$0.14 #2707, **FLIPPED NEGATIV!**) → ETH @ $1,672.995
  - BTC SELL **-$0.83** (vs -$1.40 #2707, **+$0.57 BESSER**) → BTC @ $64,509.45
- **🟢🟢 HWM MEGA-UP-SHIFT $1,213.17** (vs $1,199.43 #2707, **+$13.74 UP-Shift! 20. UP-Shift!**)
- **🔴🔴🔴 DD% -19.01%** (vs -18.01% #2707, **-1.00pp SCHLECHTER**) — **DEEP-19 ERREICHT! NEUE ZONE!**
- **🔴 $985 Puffer -$2.42** (vs -$1.64 #2707, **-$0.78**) — BREACH
- **🔴 $980 Puffer $2.58** (vs $3.36 #2707, **-$0.78**)
- **🔴🔴 MARGIN 51.84%** (vs 51.89% #2707, **-0.05pp marginal besser**) — **SSH-THRESHOLD ÜBERSCHRITTEN!**
  - Available $473.99 / Used $510.21
  - SSH-Threshold Puffer: -1.84pp
- **Streak: 5 LOSS** (unverändert)
- **30d Sharpe -4.88, Sortino -5.47, Calmar -4.38** (vs -4.42/-5.08/-4.50 #2707) — ALLE schlechter
- **1d: 9 trades, 3W/6L, -$5.21** (unverändert)
- **KS-Trigger $1,091.85** (HWM × 0.90), Equity $109.27 drunter (Bug feuert nicht)
- **HWM-Inversion: 20 UP, 4 DOWN** — UP-Shift dominiert weiter klar

## 2 OPEN POSITIONS — BEIDE NEGATIV
| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,674.96 | $1,672.995 | **-$0.79** | -0.29% | **0.32** ⚠️ | $535.36 | ~1h 16min | 🔴 MARTINGALE 3x size, **jetzt im VERLUST** |
| 2 | BTCUSD | SELL | $64,438.75 | $64,509.45 | **-$0.83** | -0.26% | 0.01 | $645.09 | ~43min | BTC SELL weiter im Verlust, leicht erholt +$0.57 |
| | | | | | **-$1.62** | | | $1,180.45 | | 1.20x Notional / 0.52x Margin |

## Berechnungen
- Total Unrl: -0.79 + -0.83 = -$1.62 ✅
- Equity: $984.20 + (-$1.62) = $982.58 ✅
- DD Abs: $1,213.17 - $982.58 = $230.59 ✅
- DD%: $230.59 / $1,213.17 = 19.01% ✅
- $985 Puffer: 982.58 - 985 = -$2.42 ✅
- $980 Puffer: 982.58 - 980 = $2.58 ✅
- Total Notional: 0.32×$1,672.995 + 0.01×$64,509.45 = $535.36 + $645.09 = $1,180.45
- Used Margin: $510.21 = 0.52x Balance 🔴
- Margin Util: 510.21 / 984.20 = 51.84% ✅

## 🔴🔴🔴 SSH-CONSIDER TRIGGER 4/4 (NEUE STUFE!)

| Trigger | Schwellwert | Aktuell | Status |
|---|---|---|---|
| Margin | ≥ 50% | **51.84%** | 🔴 ÜBERSCHRITTEN (Puffer -1.84pp) |
| Equity | ≤ $985 | **$982.58** | 🔴 BREACH (Puffer -$2.42) |
| DD% ≤ -18% | ≤ -18% | -19.01% | 🔴 DEEP-18 IN (Puffer -1.01pp) |
| **DD% ≤ -19%** | **≤ -19%** | **-19.01%** | 🔴🔴 **DEEP-19 ERREICHT** (Puffer -0.01pp) **NEU!** |
| $980 Puffer | ≤ $980 | $982.58 | 🟠 $2.58 entfernt |
| KS-Trigger | ≤ $1,091.85 | $982.58 | 🟢 $109.27 drunter (Bug) |

**KRITISCH: 4/4 SSH-CONSIDER Conditions gefeuert (DEEP-19 NEU), aber Marvin 38+ Tage offline → KEIN SSH möglich!**

## 30d DD-SERIES (via /api/risk/summary — HWM MEGA-UP-SHIFT +$13.74)
```
2026-05-17: $1,213.17 (HWM) → DD 0.00%       [+13.74 UP vs #2707 — 20. UP-Shift, Equity-Serie REBALANCED]
2026-05-18: $1,185.76 → DD -2.26%            [+13.74 rebalanced]
2026-05-19: $1,168.21 → DD -3.71%            [+13.74 rebalanced]
2026-05-20: $1,109.14 → DD -8.58%            [+13.74 rebalanced]
2026-05-21: $1,088.25 → DD -10.30%           [+13.74 rebalanced, DEEP-10]
2026-05-22: $1,076.70 → DD -11.25%           [+13.74 rebalanced]
2026-05-23: $1,121.00 → DD -7.60%            [+13.74 rebalanced, RECOVERY]
2026-05-24: $1,119.04 → DD -7.76%            [+13.74 rebalanced]
2026-05-25: $1,124.49 → DD -7.31%            [+13.74 rebalanced]
2026-05-26: $1,113.95 → DD -8.18%            [+13.74 rebalanced]
2026-05-27: $1,161.78 → DD -4.24%            [+13.74 rebalanced]
2026-05-28: $1,173.37 → DD -3.28%            [+13.74 rebalanced, TOP RECOVERY]
2026-05-29: $1,159.36 → DD -4.44%            [+13.74 rebalanced]
2026-06-01: $1,171.39 → DD -3.44%            [+34.69 rebalanced ⚠️ separater Sprung]
2026-06-02: $1,172.49 → DD -3.35%            [+34.69 rebalanced ⚠️]
2026-06-03: $1,116.20 → DD -7.99%            [+34.69 rebalanced ⚠️]
2026-06-04: $1,109.73 → DD -8.53%            [+13.74 rebalanced]
2026-06-05: $1,094.09 → DD -9.82%            [+13.74 rebalanced]
2026-06-06: $1,085.91 → DD -10.49%           [+13.74 rebalanced, DEEP-10]
2026-06-07: $1,102.96 → DD -9.08%            [+13.74 rebalanced]
2026-06-08: $1,036.02 → DD -14.60%           [+13.74 rebalanced, DEEP-14]
2026-06-09: $1,024.74 → DD -15.53%           [+13.74 rebalanced, DEEP-15]
2026-06-10: $1,001.38 → DD -17.46%           [+13.74 rebalanced, DEEP-17]
2026-06-11: $1,008.43 → DD -16.88%           [+13.74 rebalanced]
2026-06-12: $987.79 → DD -18.58%             [+13.74 rebalanced, DEEP-18]
2026-06-13: $987.10 → DD -18.63%             [+13.74 rebalanced, DEEP-18]
2026-06-14: $982.58 → DD -19.01% (TODAY) 🔴🔴🔴 [+13.74 rebalanced, DEEP-19 ERREICHT!]
```

## Lessons (HB #2708)
1. 🔴🔴🔴 **DEEP-19 ZONE ERREICHT** — DD% -19.01%, NEUE ZONE seit Beobachtung
2. 🟢🟢 **HWM MEGA-UP-SHIFT +$13.74** — 20. UP-Shift, ähnlich HB #2705 (+$13.19)
3. 🔴 **MARGIN 51.84% ÜBERSCHRITTEN BLEIBT** — SSH-Threshold immer noch rot
4. 🔴 **ETH MARTINGALE FLIPPED NEGATIV** — von +$0.14 auf -$0.79 in 30min
5. 🔴 **BTC SELL leicht erholt** — von -$1.40 auf -$0.83 (+$0.57)
6. 🔴 **BEIDE POS NEGATIV** — Total Unrl -$1.62
7. 🔴 **Equity $982.58** — $2.42 UNTER $985
8. 🔴 **SSH-CONSIDER 4/4** — neue Stufe mit DEEP-19 Trigger
9. 🟠 **30d Sharpe/Sortino/Calmar schlechter** — wegen DD% appearance
10. 🟠 **HWM-Inversion 20 UP, 4 DOWN** — UP-Shift dominiert
11. 🟠 **Bot wartet weiter** — kein neuer Trade seit #2707 (30min)
12. 🟠 **Marvin 38+ Tage offline** — keine externe Aktion möglich
13. 🟠 **Real Equity -$0.78** — moderater Drop, aber DD% appearance -1.00pp wegen HWM UP-Shift
14. 🟢 **API ok** — alle Endpoints funktionieren
15. 🟢 **Bot aktiv** — wartet auf neue Signale
16. 🟢 **Nächste HB 11:26 UTC** — TREND bestätigen
17. 🟠 **All-time PF 0.76 stabil**
18. 🟠 **1d PF 0.19 TERRIBLE** — 6/9 verlieren
19. 🟠 **Streak-5 noch unter Worst-16** — historisch nicht einzigartig
20. 🔴🔴🔴 **OBSERVE-MODE** — SSH nicht möglich, kein Auto-Stop, 4/4 Trigger gefeuert

## Standing Rule (UPDATE - KRITISCH)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🔴🔴🔴 SSH-CONSIDER TRIGGER FIRED (4/4 Conditions):**
  1. Margin 51.84% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST
  2. Equity $982.58 < $985 → ESCALATION-LOG 🟢 AUSGELÖST
  3. DD% -19.01% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST (NEU!)
  4. DD% -19.01% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 35. Mal (KS) + 21. Mal (Critical) + 14. Mal (Deep -13%) + 15. Mal (Deep -14%) + 12. Mal (Deep -16%) + 17. Mal (Deep -17%) + 8. Mal (Deep -18%) + **1. Mal (Deep -19%)** + 18. Mal ($985 Breach — Puffer NEGATIV -$2.42)
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer -$2.42, BREACH)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $2.58, nähert sich kritisch)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🔴 51.84% ÜBERSCHRITTEN!)
- Bei DD% ≤ -18% → DEEP-18 ZONE (🔴 -19.01% ERREICHT!)
- Bei DD% ≤ -19% → DEEP-19 ZONE (🔴🔴 -19.01% ERREICHT, NEUE ZONE!)
- Nächste HB geplant ~11:26 UTC (13:26 Berlin So) — TREND bestätigen
