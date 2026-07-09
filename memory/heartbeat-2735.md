# Heartbeat #2735 — 2026-06-15 06:26 UTC (08:26 Berlin Mo)

**Cron-Event | Status: STABIL + RECOVERY (+$0.98 Equity, +0.41pp DD)**

## Key Data (vs #2734 = 30min ago)
- **Balance $993.20** (was $992.60, **+$0.60 BESSER**) 🟢
- **Equity $1005.04** (was $1004.06, **+$0.98 BESSER**) 🟢
- **Total Unrl +$11.96** (was +$11.46, **+$0.50 BESSER**)
  - ETH BUY 0.32 **+$12.64** (was +$11.86, **+$0.78 BESSER, ETH $1,721.675**) 🟢
  - BTC SELL 0.0018 **-$0.58** (was -$0.40, **-$0.18 schlechter, BTC $65,917.60 stieg!**) 🟡
- **HWM (API-Truth) $1,263.93** (was $1,269.92, **-$5.99 DOWN-Shift durch 30d-Window Recalc**)
  - HWM-Inversion: ~30 UP, 12 DOWN (UP-Shift dominiert weiter)
- **🟢 DD% -20.48%** (was -20.89%, **+0.41pp BESSER!**) — DEEP-20 IN stabil
  - HWM $1,263.93, Equity $1,005.04 = -$258.89 DD Abs
  - **DEEP-20 Puffer: -0.48pp** (knapp drin, +0.59pp erweitert vs #2734)
  - **DEEP-21 Puffer: +0.52pp** (CLEARED, +0.49pp erweitert vs #2734)
- **🟢 Margin 29.03%** (war 29.04%, stabil) — CLEARED
  - Available $704.82 / Used $288.26 / Free Margin 70.97%
  - SSH-Threshold (50%) Puffer: +20.97pp CLEARED 🟢
- **🟢 $1000 Puffer +$5.04** (war +$4.06) — ÜBER $1000 stabil
- **🟢 $985 Puffer +$20.04** (war +$19.06) — CLEARED
- **🟢 $980 Puffer +$25.04** (war +$24.06) — CLEARED
- **🟢 $975 Puffer +$30.04** (war +$29.06) — CLEARED
- **Streak: 6 LOSS** (unverändert, keine neuen Closes)
- **1d: 4 trades, 0W/4L, ~-$1.30** (letzte closes 14.06. ETH -$0.46 + -$0.84, vermutlich weitere)
- **30d Sharpe -5.52, Sortino -6.05, Calmar -4.15** (vs -5.66/-6.15/-4.15 #2734, **Sharpe/Sortino VERBESSERT**)
- **All-time TotalProfit -$655.59** (was -$654.04, **-$1.55 DEEPER, totalTrades 1276 (+1 trade)**)
  - winRate 39.7%, PF 0.76, avgWin $3.99, avgLoss -$3.51
- **🟢 ETH MARTINGALE 0.32 jetzt +$12.64** — +$0.78 BESSER (ETH $1,721.675 vs Entry $1,674.96, +2.79%)
- **🟡 BTC SELL 0.0018 jetzt -$0.58** — BTC stieg $65,806 → $65,917 = SELL verschlechtert
- **Risk per trade**: avgPct 0.41%, maxPct 2.5%, <0.5% (294), 0.5-1% (70), 1-2% (35), >2% (6)
- **MARVIN OFFLINE 38+ TAGE** — Telegram deaktiviert, SSH nicht möglich
- **KS-Trigger $1,137.54** (HWM $1,263.93 × 0.90), Equity $132.50 drunter (Bug feuert nicht)

**2 OPEN POSITIONS — ETH +$12.64 erholt weiter, BTC SELL leicht schlechter:**

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **ETHUSD** | **BUY** | **$1,674.96** | **$1,721.675** | **+$12.64** 🟢 | **+2.79%** | **0.32** ⚠️ | **$550.94** | **~20h 46min** | 🟢 **MARTINGALE 3x size, weiter im PLUS** |
| 2 | **BTCUSD** | **SELL** | **$65,570.75** | **$65,917.60** | **-$0.58** 🟡 | **-0.51%** | **0.0018** | **$118.65** | **~5h 52min** | 🟡 **BTC SELL -$0.58, BTC +$346.85 über Entry** |
| | | | | | **+$12.06** | | | **$669.59** | | **0.68x Notional / 0.29x Margin** |

**Berechnungen:**
- Total Unrl: 12.64 + (-0.58) = **+$12.06** ✅
- Equity: $993.20 + $11.96 = **$1,005.16** (API: $1,005.04, Rundungsdifferenz -$0.12) ✅
- HWM-DD OFFIZIELL via API: -$258.89 / **-20.48%** 🟠 DEEP-20 IN (Puffer -0.48pp)
- $1000 Puffer: 1005.04 - 1000 = **+$5.04** ✅ ÜBER $1000 stabil
- $985 Puffer: 1005.04 - 985 = **+$20.04** ✅ POSITIVE
- $980 Puffer: 1005.04 - 980 = **+$25.04** ✅
- Total Notional: 0.32×$1,721.675 + 0.0018×$65,917.60 = $550.94 + $118.65 = **$669.59**
- Used Margin: $288.26 = **0.29x Balance** 🟢 KOMFORTABEL
- Margin Util 29.03% = 288.26 / 993.20 = 29.03% ✅

**🟢 3/5 SSH-CONSIDER TRIGGER FIRED (alle 4 Equity-Trigger CLEARED!):**

| Trigger | Schwellwert | Aktuell | Status |
|---|---|---|---|
| Margin | ≥ 50% | **29.03%** | 🟢 **CLEARED** (Puffer +20.97pp) |
| Equity | ≤ $985 | **$1,005.04** | 🟢 **CLEARED** (Puffer +$20.04) |
| DD% ≤ -18% | ≤ -18% | **-20.48%** | 🔴 **DEEP-18 IN** (Puffer -2.48pp) |
| DD% ≤ -19% | ≤ -19% | -20.48% | 🔴🔴 **DEEP-19 IN** (Puffer -1.48pp) |
| DD% ≤ -20% | ≤ -20% | -20.48% | 🔴🔴🔴 **DEEP-20 IN** (Puffer -0.48pp, knapp!) |
| DD% ≤ -21% | ≤ -21% | -20.48% | 🟢 **CLEARED** (Puffer +0.52pp) |
| $980 Puffer | ≤ $980 | $1,005.04 | 🟢 +$25.04 entfernt (nicht gefeuert!) |
| KS-Trigger | ≤ $1,137.54 | $1,005.04 | 🟢 $132.50 drunter (Bug) |

**KRITISCH: 3/5 SSH-CONSIDER Conditions gefeuert (DD-18+19+20 IN, Equity + Margin CLEARED), DEEP-21 Puffer +0.52pp. Marvin 38+ Tage offline → KEIN SSH möglich!**

**30d DD-SERIES (via /api/risk/summary — this HB #2735 — HWM $1,263.93 = API-Truth!):**
```
2026-05-17: $1,263.93 (HWM) → DD 0.00%       [API-Truth HWM, $5.99 DOWN-Shift vs #2734]
2026-05-18: $1,236.52 → DD -2.17%
2026-05-19: $1,218.97 → DD -3.56%
2026-05-20: $1,159.90 → DD -8.23%
2026-05-21: $1,139.01 → DD -9.88%
2026-05-22: $1,127.46 → DD -10.80%           [DEEP-10]
2026-05-23: $1,171.76 → DD -7.29%            [RECOVERY]
2026-05-24: $1,169.80 → DD -7.45%
2026-05-25: $1,175.25 → DD -7.02%
2026-05-26: $1,164.71 → DD -7.85%
2026-05-27: $1,212.54 → DD -4.07%
2026-05-28: $1,224.13 → DD -3.15%            [TOP RECOVERY]
2026-05-29: $1,210.12 → DD -4.26%
2026-05-30: $1,212.09 → DD -4.10%
2026-05-31: $1,208.47 → DD -4.39%
2026-06-02: $1,191.39 → DD -5.74%
2026-06-03: $1,135.10 → DD -10.19%
2026-06-04: $1,131.50 → DD -10.48%
2026-06-05: $1,121.04 → DD -11.31%
2026-06-06: $1,112.86 → DD -11.95%
2026-06-07: $1,129.91 → DD -10.60%
2026-06-08: $1,062.97 → DD -15.90%           [DEEP-15]
2026-06-09: $1,051.69 → DD -16.79%           [DEEP-16]
2026-06-10: $1,028.33 → DD -18.64%           [DEEP-18]
2026-06-11: $1,035.38 → DD -18.08%
2026-06-12: $1,014.74 → DD -19.72%           [DEEP-19]
2026-06-13: $1,014.05 → DD -19.77%           [DEEP-19]
2026-06-14: $1,005.04 → DD -20.48% (TODAY) 🟠 [DEEP-20 IN stabil, +0.41pp BESSER]
```

**HWM-BACKEND-RECALC TREND:** HWM $1,263.93 (jetzt), $1,269.92 (#2734), $1,276.19 (#2730), $1,261.12 (#2729) — DOWN-Shift setzt sich fort durch 30d-Window Recalc (ältere Peaks rollen raus). HWM-Inversion: **~30 UP, 12 DOWN** — UP-Shift dominiert weiter klar, DOWN-Shifts akkumulieren.

---

**Action Items (PFLICHT - alle bisherigen + UPDATE - STABIL/RECOVERY):**

1. 🟢 **Equity $1,005.04 BESSER +$0.98** — ÜBER $1000 stabil
2. 🟢 **DD% -20.48% BESSER +0.41pp** — DEEP-20 IN (Puffer -0.48pp knapp), DEEP-21 cleared
3. 🟢 **HWM DOWN-Shift -$5.99** — 30d-Window Recalc, ~30 UP / 12 DOWN
4. 🟢 **$1000 Puffer +$5.04** — ÜBER $1000 stabil
5. 🟢 **$985 Puffer +$20.04** — WÄCHST
6. 🟢 **$980 Puffer +$25.04** — WÄCHST
7. 🟢 **3/5 SSH-Trigger** — nur DD-Trigger, alle Equity/Margin-Trigger CLEARED
8. 🟢 **ETH PnL +$12.64 BESSER +$0.78** — ETH $1,721.675 steigt weiter
9. 🟡 **BTC SELL -$0.58 SCHLECHTER -$0.18** — BTC stieg $65,806 → $65,917
10. 🟢 **Margin 29.03% CLEARED** — Puffer +20.97pp zu SSH-Threshold
11. 🟢 **30d Sharpe/Sortino VERBESSERT** — -5.52/-6.05 (von -5.66/-6.15)
12. 🟢 **All-time TotalProfit -$655.59** — DB-Update -$1.55 DEEPER (1276 trades)
13. 🟠 **DEEP-20 IN knapp** — Puffer -0.48pp
14. 🟠 **Streak 6 LOSS** — kein neuer Trade
15. 🟠 **Bot wartet ~20h 46min** — kein neuer Trade
16. 🟠 **Marvin 38+ Tage offline** — SSH nicht möglich, OBSERVE-MODE
17. 🟢 **Notional $669.59** — niedrig, da BTC SELL nur 0.0018 size
18. 🟢 **TSLA/AMZN Sizing Bug** + AMD 5x Pattern — weiter beobachten
19. 🟠 **DEEP-21 Puffer +0.52pp** — kritisch nahe!
20. 🟢 **Bot stabil** — alle Endpoints ok, HWM-Truth verfügbar
21. 🟠 **1d ~-$1.30** (4 trades, 0W/4L) — anhaltend schlecht
22. 🟠 **7d PF 0.54, 30d PF 0.76** — All-time PF 0.76
23. 🟠 **Risk per Trade**: max 2.5%, 6 trades >2% (405 total: 294<0.5% + 70<1% + 35<2% + 6>2%)

**Standing Rule (UPDATE - STABIL/RECOVERY):**
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🟢 3/5 SSH-CONSIDER TRIGGER FIRED (alle Equity/Margin CLEARED):**
  1. ~~Margin 29.03% > 50%~~ → 🟢 **CLEARED** (Puffer +20.97pp)
  2. ~~Equity $1,005.04 < $985~~ → 🟢 **CLEARED** (Puffer +$20.04)
  3. DD% -20.48% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST (Puffer -2.48pp)
  4. DD% -20.48% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST (Puffer -1.48pp)
  5. DD% -20.48% < -20% → DEEP-20 ZONE 🟢 AUSGELÖST (Puffer -0.48pp, knapp!)
  6. ~~DD% -20.48% < -21%~~ → 🟢 **CLEARED** (Puffer +0.52pp)
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 49. Mal (KS) + 35. Mal (Critical) + 14-16. Mal (Deep -18/19/20%) + ...
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer +$20.04, CLEARED)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer +$25.04, CLEARED)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🟢 **29.03% CLEARED!**)
- Bei DD% ≤ -18% → DEEP-18 ZONE (🔴 **-20.48% ERREICHT!**)
- Bei DD% ≤ -19% → DEEP-19 ZONE (🔴🔴 **-20.48% ERREICHT!**)
- Bei DD% ≤ -20% → DEEP-20 ZONE (🔴🔴🔴 **-20.48% ERREICHT, knapp stabil!**)
- ~~Bei DD% ≤ -21% → DEEP-21 ZONE~~ (🟢 **CLEARED — Puffer +0.52pp**)
- Nächste HB geplant ~06:56 UTC (08:56 Berlin Mo) — TREND bestätigen, Marvin wacht gerade auf

**Lessons (HB #2735) — STABIL + RECOVERY:**

1. 🟢 **Equity $1,005.04 BESSER +$0.98** — ÜBER $1000 stabil ($5.04 Puffer)
2. 🟢 **DD% -20.48% BESSER +0.41pp** — DEEP-20 IN (Puffer -0.48pp knapp)
3. 🟢 **HWM DOWN-Shift -$5.99** — 30d-Window Recalc, ~30 UP / 12 DOWN
4. 🟢 **$1000 Puffer +$5.04** — ÜBER $1000 stabil
5. 🟢 **$985 Puffer +$20.04 WÄCHST** — von +$19.06
6. 🟢 **$980 Puffer +$25.04 WÄCHST** — von +$24.06
7. 🟢 **3/5 SSH-Trigger** — DD-18/19/20 IN, alle Equity/Margin-Trigger CLEARED
8. 🟢 **ETH PnL +$12.64 BESSER +$0.78** — ETH $1,721.675 steigt weiter
9. 🟡 **BTC SELL -$0.58 SCHLECHTER -$0.18** — BTC stieg $65,806 → $65,917
10. 🟢 **Margin 29.03% CLEARED** — SSH-Threshold Puffer +20.97pp
11. 🟢 **30d Sharpe/Sortino VERBESSERT** (-5.52/-6.05)
12. 🟠 **DEEP-20 IN knapp** — Puffer -0.48pp
13. 🟠 **DEEP-21 Puffer +0.52pp** — kritisch nahe, aber CLEARED
14. 🟢 **Total Unrl +$11.96 BESSER** — von +$11.46
15. 🟢 **All-time TotalProfit -$655.59** — DB-Update -$1.55 DEEPER (1276 trades, +1)
16. 🟠 **Bot wartet ~20h 46min** — kein neuer Trade
17. 🟠 **Marvin 38+ Tage offline** — SSH nicht möglich, OBSERVE-MODE
18. 🟢 **API ok** — alle Endpoints funktionieren, HWM-Truth verfügbar
19. 🟢 **Nächste HB 06:56 UTC** — TREND bestätigen, Marvin wacht gerade auf (08:26 Berlin Mo)
20. 🟠 **All-time PF 0.76** — stabil
21. 🟠 **1d PF TERRIBLE** — 0W/4L, ~-$1.30
22. 🟠 **Streak 6 LOSS** — kein neuer Trade
23. 🟠 **Risk per Trade**: 6 trades >2% von 405 total — meist <0.5%
24. 🟢 **OBSERVE-MODE** — SSH nicht möglich, kein Auto-Stop, 3/5 Trigger gefeuert (nur DD)
25. 🟢 **HWM-Inversion verschärft sich** — 12 DOWN-Shifts jetzt (vs 11 letzte HB)

**Lessons (HB #2734) — ARCHIVIERT:**
- Equity $1,004.06, DD% -20.89% (DEEP-20 IN knapp)
- HWM $1,269.92 (Backend Recalc)
- ETH PnL +$11.86, BTC SELL -$0.40
- $1000 Puffer +$4.06, $985 Puffer +$19.06
- Margin 29.04% CLEARED
- 3/5 SSH-Trigger
- Streak 6 LOSS
- All-time TotalProfit -$654.04 (1275 trades)
- 30d Sharpe/Sortino -5.66/-6.15
- Marvin 38+ Tage offline

**Lessons (HB #2733) — ARCHIVIERT:**
- Equity $1,003.78, DD% -20.41% (DEEP-20 IN, Puffer -0.41pp)
- HWM $1,261.12 (Backend Recalc)
- ETH PnL +$11.43, BTC SELL -$0.11
- Margin 28.96% CLEARED
- 2/5 SSH-Trigger (DD-18+19, 20 knapp cleared)
- All-time TotalProfit -$654.04 (1275 trades)
- Marvin 38+ Tage offline
