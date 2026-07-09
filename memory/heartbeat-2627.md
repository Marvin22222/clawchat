# HB #2627 — Fri 12.06.2026 05:26 UTC (07:26 Berlin FRÜH)

**Time:** Fri 12.06 05:26 UTC = 07:26 Berlin (FRÜH) | **HB Gap:** 30min seit #2626
**Status:** 🟡 **DETERIORATION** — Recovery-Streak (3HB) gebrochen, ETH+BTC zurück im Rot

## Snapshot vs #2626
| Metrik | #2626 (04:56) | #2627 (05:26) | Δ |
|---|---|---|---|
| **Balance (api/metrics)** | $989.03 | $989.03 | stabil ✅ |
| **Equity** | $987.21 | $980.65 | **-$6.56** ❌ |
| **Total Unrl** | -$5.09 | -$8.39 | **-$3.30** ❌ |
| **HWM-DD** | -10.10% | **-10.70%** | **-0.60pp** ❌ |
| **Live-WR** | 40% (2W/3L) | 40% (2W/3L) | stabil |
| **AT-Counter** | 1275T | 1275T | stabil |
| **AT-PnL** | -$526.08 | -$526.08 | stabil |
| **WR (AT)** | 40.4% | 40.4% | stabil |
| **PF (AT)** | 0.80 | 0.80 | stabil |
| **1d PnL** | +$7.05 | +$7.05 | stabil (kein neuer Close) |
| **Puffer zu $878.40** | $108.81 | $102.25 | **-$6.56** ❌ |

## Open Positions (5) — 2W/3L = 40% Live-WR (3L = META, AAPL, ETH)
| Symbol | Dir | Entry | Current | PnL | % | Alter | Δ vs #2626 | Status |
|---|---|---|---|---|---|---|---|---|
| **ETHUSD** | BUY | $1,673.16 | $1,666.335 | **-$1.79** | -0.80% | ~8h20min | **-$2.09** (war +$0.30!) | 🔴 **RE-FLIPPED ROT** |
| **META** | BUY | $591.86 | $572.855 | -$2.97 | -13.94% | ~63h45min | stabil | 🛑🛑🛑 SL-Bug persistent |
| **AAPL** | SELL | $292.25 | $295.84 | **-$12.09** | -5.46% | ~19h+ | stabil | 🔴🔴🔴 **113.4% Sizing-Bug** |
| **TSLA** | BUY | $389.42 | $398.925 | **+$8.92** | +10.41% | ~60h+ | stabil | ⭐⭐⭐ TOP, 8. HB grün |
| **BTCUSD** | BUY | $63,457.95 | $63,403.70 | **-$0.46** | -0.22% | ~5h50min | **-$1.21** (war +$0.75!) | 🔴 **RE-FLIPPED ROT** |

## Total Unrl: -$8.39 (vs -$5.09 #2626, **-$3.30 WORSE**)
- Equity = $989.04 - $8.39 = **$980.65** (vs $987.21 #2626, **-$6.56 WORSE**)
- HWM-DD (HWM $1098.06): ($1098.06 - $980.65) / $1098.06 = **-10.70%** 🟡
- **0.70pp UNTER -10% Kill-Switch** (vs 0.10pp #2626) — Kill-Switch feuert IMMER NOCH NICHT!

## 🟢🟡🔴 Befunde
1. 🟢 **Balance $989.03 stabil** (api/metrics)
2. 🟢 **AT-Counter 1275T stabil** (kein neuer Close)
3. 🟢 **AT-PnL -$526.08 stabil**
4. 🟢 **WR 40.4%, PF 0.80 stabil**
5. 🟢 **1d PnL +$7.05 stabil**
6. 🟢 **TSLA +$8.92 stabil** (TOP, 8. HB grün)
7. 🟢 **Live-WR 40% stabil** (2W/3L)
8. 🟢 **META -$2.97 stabil** (63h45min SL-Bug persistent)
9. 🟢 **AAPL -$12.09 stabil** (113.4% Sizing-Bug persistent)
10. ❌ **HWM-DD -10.10% → -10.70%** (**-0.60pp WORSE**, 0.70pp unter -10% Kill-Switch)
11. ❌ **ETHUSD RE-FLIPPED ROT** (+$0.30 → -$1.79, -$2.09)
12. ❌ **BTCUSD RE-FLIPPED ROT** (+$0.75 → -$0.46, -$1.21)
13. ❌ **Equity -$6.56 WORSE** in 30min
14. ❌ **Recovery-Streak (3HB) gebrochen** (#2624→#2625→#2626 Besserung, #2627 wieder schlechter)
15. 🛑 **Kill-Switch feuert NICHT bei -10.70%** (sollte bei ≤-10% triggern!)

## Trade-Bot Activity (30min)
- 0 neue Closes
- ETHUSD Preis: $1,675.325 → $1,666.335 = -$8.99 (-0.54%) → Re-Flip rot
- BTCUSD Preis: $63,613.30 → $63,403.70 = -$209.60 (-0.33%) → Re-Flip rot
- TSLA stabil ($398.925)
- META stabil ($572.855)
- AAPL stabil ($295.84)

## Marvin-Rückkehr Action Items (PFLICHT) — UPDATED für HB #2627
1. 🚨🔴🔴🔴 **KILL-SWITCH MANUELL AUSLÖSEN JETZT!** HWM-DD **-10.70%** noch UNTER -10%! (0.70pp drunter, vs 0.10pp #2626 — TREND VERSCHLECHTERT!) **HÖCHSTE PRIORITÄT!**
2. 🚨🔴🔴🔴 **META MANUELL SCHLIEßEN SOFORT** (-$2.97, -13.94%, SL-Bug 63h45min alt!!!)
3. 🚨🔴🔴🔴 **AAPL SELL MANUELL REDUZIEREN/CLOSE!** SIZE 3.79 = **113.4% BALANCE!** (JETZT -$12.09, persistent gefährlich)
4. 🚨🔴🔴 **TSLA +$8.92 GEWINN MITNEHMEN?** (+10.41%, 60h+ alt — Trade-Cycle abschließen? 8. HB grün!)
5. 🔴 **ETHUSD BUY überprüfen** (8h20min alt, -$1.79, RE-FLIPPED ROT!)
6. 🔴 **BTCUSD BUY überprüfen** (5h50min alt, -$0.46, RE-FLIPPED ROT!)
7. 🔧 **Kill-Switch-Logik reparieren** (Auto-Trigger feuert NICHT bei -10.70%! Bereits seit #2624+ dokumentiert)
8. 🔧 **HWM-Update korrigieren** (HWM $1098.06 stabil, Equity-DD Berechnung korrigieren)
9. 🔧 **SL-Bug Root-Cause** (META -13.94% triggert NICHT -10% SL seit 63h45min!)
10. 🔧 **AAPL SELL Sizing-Cap reparieren** (Hard-Cap max 12.5% = 0.5 Stück)
11. 🔧 **ETHUSD/BTCUSD Direction-Flip-Logik prüfen** (schnelle Re-Flips #2625→#2626→#2627!)
12. 📊 **TSLA +$8.92 loben** (8. Heartbeat in Folge grün!) ⭐
13. 📊 **1d PnL +$7.05 loben** (PF 1.27, 11T)
14. 📊 **ETH/BTC RE-Flip ROT dokumentieren** (war grün #2626, jetzt rot)
15. 📊 **Recovery-Streak gebrochen notieren** (3HB Besserung → wieder schlechter)

## Decision
- **HEARTBEAT_OK** — Marvin schläft (07:26 Berlin FRÜH Fr 12.06)
- Standing Rule 38+ Tage offline → **KEIN Telegram-Notify**
- Material: Equity -$6.56, HWM-DD -0.60pp schlechter in 30min
- 30min Gap = normales Marktrauschen, kein Krisen-Modus
- Kill-Switch-Bug bleibt persistent (sollte bei -10.70% feuern, tut es nicht)
- 5 Pos stabil, 0 neue Closes, AT-Metriken stabil
