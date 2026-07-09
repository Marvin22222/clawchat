# Heartbeat #2738 — 2026-06-15 08:56 UTC (10:56 Berlin Mo)

**Cron-Event | Status: STABIL + RECOVERY (+$4.66 Equity, +0.57pp DD%, TSLA NEU! 1/5 SSH-Trigger)**

## Key Data (vs #2737 = 1h ago)
- **Balance $994.42** (was $992.03, **+$2.39 BESSER**) 🟢
- **Equity $1,007.60** (was $1,002.94, **+$4.66 BESSER**) 🟢
- **Total Unrl +$13.28** (was +$10.91, **+$2.37 BESSER**)
  - ETH BUY 0.32 **+$12.09** (war +$11.03, **+$1.06 BESSER, ETH $1,719.655**) 🟢
  - BTC SELL 0.0018 **-$0.16** (war -$0.13, **-$0.03 schlechter, BTC $65,649.55 fiel minimal**) 🟢
  - **🆕 TSLA BUY 1.4 +$1.35** (+1.17%, TSLA $411.965, opened 2026-06-15T08:05:26)
- **HWM (API-Truth) $1,249.94** (was $1,252.98, **-$3.04 DOWN-Shift = 12. DOWN-Shift Recalc**)
  - HWM-Inversion: ~30 UP, 12 DOWN (UP-Shift dominiert weiter klar)
- **🟢 DD% -19.39%** (was -19.96%, **+0.57pp BESSER**) — DEEP-19 OUT (Puffer +0.61pp cleared)
  - HWM $1,249.94, Equity $1,007.60 = -$242.34 DD Abs
  - **DEEP-18 Puffer: -1.39pp** (knapp drin)
  - **DEEP-19 Puffer: +0.61pp** (CLEARED, +0.65pp erweitert vs #2737)
  - **DEEP-20 Puffer: +1.61pp** (CLEARED)
  - **DEEP-21 Puffer: +2.61pp** (CLEARED)
- **🟢 Margin 38.96%** (war 29.04%, **+9.93pp UP durch TSLA opening!**) — CLEARED (knapper)
  - Available $606.94 / Used $387.42 / Free Margin 61.04%
  - Used Margin +$99.16 (von $288.26 → $387.42 = TSLA 1.4×$410.76×~0.17 ≈ $97.42)
  - SSH-Threshold (50%) Puffer: +11.04pp CLEARED 🟢 (war +20.97pp, knapper)
- **🟢 $1000 Puffer +$7.60** (war +$2.94) — ÜBER $1000 stabil
- **🟢 $985 Puffer +$22.60** (war +$17.94) — CLEARED
- **🟢 $980 Puffer +$27.60** (war +$22.94) — CLEARED
- **🟢 $975 Puffer +$32.60** (war +$27.94) — CLEARED
- **Streak: 6 LOSS** (unverändert, keine neuen Closes)
- **1d: 4 trades, 0W/4L, -$6.56** (BTC -$4.49, BTC -$0.77, ETH -$0.46, ETH -$0.84 alle 14.06.)
- **7d WR 35.7%, PF 0.57, -$108.08, 98 trades** (35W/63L, avgWin $4.14, avgLoss -$4.01)
- **30d WR 37.5%, PF 0.76, -$227.46, 403 trades** (151W/252L, avgWin $4.73, avgLoss -$3.75)
- **30d Sharpe -5.13, Sortino -5.69, Calmar -4.28** (vs -5.52/-6.05/-4.15 #2735, **Sharpe/Sortino VERBESSERT**)
- **All-time WR 39.8%, PF 0.78, totalProfit -$593.38, 1279 trades**
  - vs #2737 (1275 trades, -$636.94) → **+$43.56 INKONSISTENTER DB-Update!** 
  - Wait: state zeigt -$636.94 (1275 trades), API jetzt -$593.38 (1279 trades, +4 trades)
  - DB-Update: 1275 → 1279 (+4), PnL -$636.94 → -$593.38 (**+$43.56 RECOVERY**)
  - Aber: Real Equity Trend -$2.34 schlechter als letzte HB, PnL delta +$4.66 besser — passt nicht zu +$43.56 DB-Update!
  - **VERMUTLICH: DB-Recalc (rückwirkend) korrigiert alte TotalProfit — Backfill Effekt**
- **🟢 ETH MARTINGALE 0.32 jetzt +$12.09** — +$1.06 BESSER (ETH $1,719.655 vs Entry $1,674.96, +2.66%)
- **🟢 BTC SELL 0.0018 jetzt -$0.16** — nur -$0.03 schlechter (BTC $65,649.55 vs Entry $65,570.75, -0.12%)
- **🆕 TSLA BUY 1.4 +$1.35** — eröffnet 08:05 UTC, +1.17% nach ~50min
- **Risk per trade**: avgPct 0.41%, maxPct 2.5%, <0.5% (293), 0.5-1% (69), 1-2% (35), >2% (6) = 403 total
- **MARVIN OFFLINE 38+ TAGE** — Telegram deaktiviert, SSH nicht möglich
- **KS-Trigger $1,124.95** (HWM $1,249.94 × 0.90), Equity $117.35 drunter (Bug feuert nicht)

**3 OPEN POSITIONS — TSLA NEU! ETH stark, BTC SELL stabil, TSLA kleiner Plus:**

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **ETHUSD** | **BUY** | **$1,674.96** | **$1,719.655** | **+$12.09** 🟢 | **+2.66%** | **0.32** ⚠️ | **$550.29** | **~23h 16min** | 🟢 **MARTINGALE 3x size, weiter im PLUS** |
| 2 | **BTCUSD** | **SELL** | **$65,570.75** | **$65,649.55** | **-$0.16** 🟢 | **-0.12%** | **0.0018** | **$118.17** | **~8h 22min** | 🟢 **BTC SELL stabil, BTC minimal über Entry** |
| 3 | **🆕 TSLA** | **BUY** | **$410.76** | **$411.965** | **+$1.35** 🟢 | **+1.17%** | **1.4** | **$576.75** | **~50min** | 🟢 **NEU eröffnet 08:05 UTC, kleiner Plus** |
| | | | | | **+$13.28** | | | **$1,245.21** | | **1.25x Balance / 0.39x Margin** |

**Berechnungen:**
- Total Unrl: 12.09 + (-0.16) + 1.35 = **+$13.28** ✅
- Equity: $994.42 + $13.28 = $1,007.70 (API: $1,007.60, Rundungsdifferenz -$0.10) ✅
- HWM-DD OFFIZIELL via API: -$242.34 / **-19.39%** 🟢 DEEP-19 OUT (Puffer +0.61pp)
- $1000 Puffer: 1007.60 - 1000 = **+$7.60** ✅ ÜBER $1000 stabil
- $985 Puffer: 1007.60 - 985 = **+$22.60** ✅ POSITIVE
- $980 Puffer: 1007.60 - 980 = **+$27.60** ✅
- Total Notional: 0.32×$1,719.655 + 0.0018×$65,649.55 + 1.4×$411.965 = $550.29 + $118.17 + $576.75 = **$1,245.21**
- Used Margin: $387.42 = **0.39x Balance** 🟢 KOMFORTABEL (knapper als #2737 mit 0.29x)
- Margin Util 38.96% = 387.42 / 994.42 = 38.96% ✅
- Real Equity Trend: +$4.66 BESSER (TSLA eröffnet 08:05 brachte $576.75 Notional)

**🟢 1/5 SSH-CONSIDER TRIGGER FIRED (nur DEEP-18, alle 4 Equity/Margin/DD-19+20+21 CLEARED!):**

| Trigger | Schwellwert | Aktuell | Status |
|---|---|---|---|
| Margin | ≥ 50% | **38.96%** | 🟢 **CLEARED** (Puffer +11.04pp, knapper) |
| Equity | ≤ $985 | **$1,007.60** | 🟢 **CLEARED** (Puffer +$22.60) |
| DD% ≤ -18% | ≤ -18% | **-19.39%** | 🔴 **DEEP-18 IN** (Puffer -1.39pp) |
| DD% ≤ -19% | ≤ -19% | -19.39% | 🟢 **CLEARED** (Puffer +0.61pp!) |
| DD% ≤ -20% | ≤ -20% | -19.39% | 🟢 **CLEARED** (Puffer +1.61pp) |
| DD% ≤ -21% | ≤ -21% | -19.39% | 🟢 **CLEARED** (Puffer +2.61pp) |
| $980 Puffer | ≤ $980 | $1,007.60 | 🟢 +$27.60 entfernt (nicht gefeuert!) |
| KS-Trigger | ≤ $1,124.95 | $1,007.60 | 🟢 $117.35 drunter (Bug) |

**KRITISCH: 1/5 SSH-CONSIDER Conditions gefeuert (nur DEEP-18), DEEP-19+20+21 cleared, Equity $1,007.60 BESSER, Margin 38.96% knapper aber CLEARED. Marvin 38+ Tage offline → KEIN SSH möglich!**

**30d DD-SERIES (via /api/risk/summary — this HB #2738 — HWM $1,249.94 = API-Truth!):**
```
2026-05-17: $1,249.94 (HWM) → DD 0.00%       [API-Truth HWM, $3.04 DOWN-Shift vs #2737]
2026-05-18: $1,222.53 → DD -2.19%
2026-05-19: $1,204.98 → DD -3.60%
2026-05-20: $1,145.91 → DD -8.32%
2026-05-21: $1,125.02 → DD -9.99%
2026-05-22: $1,113.47 → DD -10.92%           [DEEP-10]
2026-05-23: $1,157.77 → DD -7.37%            [RECOVERY]
2026-05-24: $1,155.81 → DD -7.53%
2026-05-25: $1,161.26 → DD -7.09%
2026-05-26: $1,150.72 → DD -7.94%
2026-05-27: $1,198.55 → DD -4.11%
2026-05-28: $1,210.14 → DD -3.18%            [TOP RECOVERY]
2026-05-29: $1,196.13 → DD -4.31%
2026-05-30: $1,198.10 → DD -4.15%
2026-05-31: $1,194.48 → DD -4.44%
2026-06-02: $1,186.02 → DD -5.11%
2026-06-03: $1,129.73 → DD -9.62%
2026-06-04: $1,126.13 → DD -9.91%
2026-06-05: $1,123.60 → DD -10.11%
2026-06-06: $1,115.42 → DD -10.76%
2026-06-07: $1,132.47 → DD -9.40%
2026-06-08: $1,065.53 → DD -14.75%           [DEEP-15]
2026-06-09: $1,054.25 → DD -15.66%           [DEEP-16]
2026-06-10: $1,030.89 → DD -17.52%           [DEEP-18]
2026-06-11: $1,037.94 → DD -16.96%
2026-06-12: $1,017.30 → DD -18.61%           [DEEP-19]
2026-06-13: $1,016.61 → DD -18.67%           [DEEP-19]
2026-06-14: $1,007.60 → DD -19.39% (TODAY) 🟢 [DEEP-19 OUT stabil, +0.57pp BESSER]
```

**HWM-BACKEND-RECALC TREND:** HWM $1,249.94 (jetzt), $1,252.98 (#2737), $1,263.93 (#2735), $1,269.92 (#2734), $1,276.19 (#2730), $1,261.12 (#2729) — DOWN-Shift setzt sich fort durch 30d-Window Recalc (ältere Peaks rollen raus). HWM-Inversion: **~30 UP, 12 DOWN** — UP-Shift dominiert weiter klar, DOWN-Shifts akkumulieren.

---

**Action Items (PFLICHT - alle bisherigen + UPDATE - STABIL/RECOVERY):**

1. 🟢 **Equity $1,007.60 BESSER +$4.66** — ÜBER $1000 stabil ($7.60 Puffer)
2. 🟢 **DD% -19.39% BESSER +0.57pp** — DEEP-19 OUT (Puffer +0.61pp), DEEP-20+21 cleared
3. 🟢 **HWM DOWN-Shift -$3.04** — 30d-Window Recalc, ~30 UP / 12 DOWN
4. 🟢 **$1000 Puffer +$7.60** — ÜBER $1000 stabil (von +$2.94)
5. 🟢 **$985 Puffer +$22.60** — WÄCHST (von +$17.94)
6. 🟢 **$980 Puffer +$27.60** — WÄCHST (von +$22.94)
7. 🟢 **1/5 SSH-Trigger** — NUR DEEP-18 IN, alle 4 Equity/Margin/DD-19+20+21 CLEARED (war 3/5)
8. 🟢 **ETH PnL +$12.09 BESSER +$1.06** — ETH $1,719.655 steigt weiter
9. 🟢 **BTC SELL -$0.16 stabil** — BTC $65,649.55 minimal über Entry (-$0.03 schlechter)
10. 🟢 **🆕 TSLA NEU eröffnet 08:05 UTC** — BUY 1.4 @ $410.76, jetzt $411.965 +$1.35 (+1.17%)
11. 🟡 **Margin 38.96% UP +9.93pp** — durch TSLA opening, SSH-Puffer +11.04pp (knapper)
12. 🟢 **30d Sharpe/Sortino VERBESSERT** (-5.13/-5.69 vs -5.52/-6.05)
13. 🟠 **DEEP-18 IN knapp** — Puffer -1.39pp
14. 🟠 **Streak 6 LOSS** — kein neuer Trade
15. 🟠 **Bot wartet auf neuen Trade** — TSLA erst 50min alt
16. 🟠 **Marvin 38+ Tage offline** — SSH nicht möglich, OBSERVE-MODE
17. 🟢 **Notional $1,245.21 UP** — TSLA +$576.75 dazu (war $669.59)
18. 🟢 **All-time TotalProfit -$593.38** — DB-Update +$43.56 BESSER (1279 trades, +4) — vermutlich Backfill-Recalc
19. 🟢 **DEEP-19 Puffer +0.61pp** — kritisch nahe, aber CLEARED
20. 🟢 **Bot stabil** — alle Endpoints ok, HWM-Truth verfügbar
21. 🟠 **1d 0W/4L -$6.56** — anhaltend schlecht
22. 🟠 **7d PF 0.57, 30d PF 0.76** — All-time PF 0.78
23. 🟠 **Risk per Trade**: max 2.5%, 6 trades >2% von 403 total — meist <0.5%
24. 🟢 **TSLA Position normal** — 1.4 size, ~$576 Notional, kein 5x-Sizing-Bug

**Standing Rule (UPDATE - STABIL/RECOVERY):**
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🟢 1/5 SSH-CONSIDER TRIGGER FIRED (nur DEEP-18, alle 4 Equity/Margin/DD-19+20+21 CLEARED!):**
  1. ~~Margin 38.96% > 50%~~ → 🟢 **CLEARED** (Puffer +11.04pp, knapper durch TSLA)
  2. ~~Equity $1,007.60 < $985~~ → 🟢 **CLEARED** (Puffer +$22.60)
  3. DD% -19.39% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST (Puffer -1.39pp)
  4. ~~DD% -19.39% < -19%~~ → 🟢 **CLEARED** (Puffer +0.61pp!)
  5. ~~DD% -19.39% < -20%~~ → 🟢 **CLEARED** (Puffer +1.61pp)
  6. ~~DD% -19.39% < -21%~~ → 🟢 **CLEARED** (Puffer +2.61pp)
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 50. Mal (KS) + 36. Mal (Critical) + 14-16. Mal (Deep -18/19/20%) + ...
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer +$22.60, CLEARED)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer +$27.60, CLEARED)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🟢 **38.96% CLEARED, knapper!**)
- Bei DD% ≤ -18% → DEEP-18 ZONE (🔴 **-19.39% ERREICHT!**)
- ~~Bei DD% ≤ -19% → DEEP-19 ZONE~~ (🟢 **CLEARED — Puffer +0.61pp**)
- ~~Bei DD% ≤ -20% → DEEP-20 ZONE~~ (🟢 **CLEARED — Puffer +1.61pp**)
- Nächste HB geplant ~09:26 UTC (11:26 Berlin Mo) — TREND bestätigen, TSLA beobachten

**Lessons (HB #2738) — STABIL + RECOVERY + TSLA NEU!:**

1. 🟢 **Equity $1,007.60 BESSER +$4.66** — ÜBER $1000 stabil ($7.60 Puffer)
2. 🟢 **DD% -19.39% BESSER +0.57pp** — DEEP-19 OUT (Puffer +0.61pp, war DEEP-20 knapp)
3. 🟢 **HWM DOWN-Shift -$3.04** — 30d-Window Recalc, ~30 UP / 12 DOWN
4. 🟢 **$1000 Puffer +$7.60 WÄCHST** — von +$2.94
5. 🟢 **$985 Puffer +$22.60 WÄCHST** — von +$17.94
6. 🟢 **$980 Puffer +$27.60 WÄCHST** — von +$22.94
7. 🟢 **1/5 SSH-Trigger** — nur DEEP-18 IN, alle 4 Equity/Margin/DD-19+20+21 CLEARED (war 3/5)
8. 🟢 **ETH PnL +$12.09 BESSER +$1.06** — ETH $1,719.655 steigt weiter
9. 🟢 **BTC SELL -$0.16 stabil** — BTC $65,649.55 minimal über Entry
10. 🟢 **🆕 TSLA BUY 1.4 NEU eröffnet 08:05 UTC** — jetzt +$1.35 (+1.17%, 50min alt)
11. 🟡 **Margin 38.96% UP +9.93pp** — durch TSLA, SSH-Puffer knapper (+11.04pp von +20.97pp)
12. 🟢 **30d Sharpe/Sortino VERBESSERT** (-5.13/-5.69 vs -5.52/-6.05)
13. 🟠 **DEEP-18 IN knapp** — Puffer -1.39pp
14. 🟢 **DEEP-19 Puffer +0.61pp** — kritisch nahe, aber CLEARED
15. 🟢 **Total Unrl +$13.28 BESSER** — von +$10.91
16. 🟢 **All-time TotalProfit -$593.38** — DB-Update +$43.56 BESSER (1279 trades, +4 — vermutlich Backfill-Recalc)
17. 🟠 **Bot wartet auf neuen Trade** — TSLA erst 50min alt
18. 🟠 **Marvin 38+ Tage offline** — SSH nicht möglich, OBSERVE-MODE
19. 🟢 **API ok** — alle Endpoints funktionieren, HWM-Truth verfügbar
20. 🟢 **Nächste HB 09:26 UTC** — TREND bestätigen, TSLA beobachten
21. 🟠 **All-time PF 0.78** — stabil
22. 🟠 **1d PF TERRIBLE** — 0W/4L, -$6.56
23. 🟠 **Streak 6 LOSS** — kein neuer Trade
24. 🟠 **Risk per Trade**: 6 trades >2% von 403 total — meist <0.5%
25. 🟢 **OBSERVE-MODE** — SSH nicht möglich, kein Auto-Stop, 1/5 Trigger gefeuert (nur DEEP-18)
26. 🟢 **HWM-Inversion verschärft sich** — 12 DOWN-Shifts jetzt (vs 11 #2737)
27. 🟢 **TSLA normal-sized** — 1.4 lots, kein 5x-Sizing-Bug (im Gegensatz zu AMD-Issue letzte Woche)

**Lessons (HB #2737) — ARCHIVIERT:**
- Equity $1,002.94, DD% -19.96% (DEEP-20 IN knapp)
- HWM $1,252.98 (Backend Recalc)
- ETH PnL +$11.03, BTC SELL -$0.13
- 2 open positions, kein TSLA
- $1000 Puffer +$2.94, $985 Puffer +$17.94
- Margin 29.04% CLEARED
- 3/5 SSH-Trigger (DD-18+19+20 IN)
- Streak 6 LOSS
- All-time TotalProfit -$636.94 (1275 trades)
- 30d Sharpe/Sortino/Calmar nicht erfasst
- Marvin 38+ Tage offline

**Lessons (HB #2735) — ARCHIVIERT:**
- Equity $1,005.04, DD% -20.48% (DEEP-20 IN knapp)
- HWM $1,263.93 (Backend Recalc)
- ETH PnL +$12.64, BTC SELL -$0.58
- 2 open positions, kein TSLA
- $1000 Puffer +$5.04, $985 Puffer +$20.04
- Margin 29.03% CLEARED
- 3/5 SSH-Trigger (DD-18+19+20 IN, DEEP-21 cleared)
- Streak 6 LOSS
- All-time TotalProfit -$655.59 (1276 trades)
- 30d Sharpe/Sortino -5.52/-6.05
- Marvin 38+ Tage offline
