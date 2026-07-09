# Heartbeat #2739 — 2026-06-15 09:26 UTC (11:26 Berlin Mo)

**Cron-Event | Status: ⚠️ DD% DEEP-19 IN ZURÜCK + MARGIN BREACH (63.7%) + 2 NEUE POSITIONEN! Equity -$5.00, 5 Open Pos, 3/5 SSH-Trigger**

## 🔴 Key Deterioration (vs #2738 = 30min ago)
- **Balance $991.75** (was $994.42, **-$2.67 SCHLECHTER**) 🔴
- **Equity $1,002.60** (was $1,007.60, **-$5.00 SCHLECHTER**) 🔴
- **Total Unrl +$11.02** (was +$13.28, **-$2.26 schlechter**)
  - ETH BUY 0.32 **+$12.66** (war +$12.09, **+$0.57 BESSER, ETH $1,721.735**)
  - BTC SELL 0.0018 **-$0.16** (war -$0.16, **unverändert**)
  - TSLA BUY 1.4 **+$0.47** (war +$1.35, **-$0.88 abgegeben, TSLA $411.325 von $411.965**)
  - 🆕 MSTR BUY 3.93 **-$1.83** (-1.77%, MSTR $131.155, opened 08:58 UTC)
  - 🆕 META SELL 1.56 **-$0.12** (-0.07%, META $579.395, opened 09:03 UTC)
- **🔴 HWM (API) $1,252.85** (was $1,249.94, **+$2.91 UP-Shift** durch 30d-Window Recalc)
  - HWM-Inversion: ~30 UP, 12 DOWN (UP-Shift dominiert)
- **🔴🔴 DD% -19.97%** (was -19.39%, **-0.58pp TIEFER, DEEP-19 IN ZURÜCK!**)
  - HWM $1,252.85, Equity $1,002.60 = -$250.25 DD Abs (Max-30d)
  - **🔴 DEEP-18 Puffer: -1.97pp** (knapp drin)
  - **🔴 DEEP-19 Puffer: -0.97pp** (IN! war +0.61pp cleared)
  - **🔴 DEEP-20 Puffer: -0.03pp** (KNAPP IN! war +1.61pp cleared)
  - **🟡 DEEP-21 Puffer: +0.97pp** (CLEARED, knapp)
- **🔴🔴🔴 MARGIN 63.7%** (was 38.96%, **+24.74pp MASSIVER ANSTIEG!**) — **SSH-Threshold 50% BREACHED!**
  - Available $360.02 / Used $631.84 / Free Margin 36.3%
  - **SSH-Puffer: -13.7pp (NICHT CLEARED!)** — war +11.04pp cleared #2738
  - Used Margin +$244.42 (von $387.42 → $631.84) durch 2 NEUE Positions (MSTR $515 notional + META $903 notional ≈ $284 zusätzliche Used bei ~4x leverage)
- **🔴 $1000 Puffer +$2.60** (war +$7.60) — knapp ÜBER $1000!
- **🟢 $985 Puffer +$17.60** (war +$22.60) — noch im Puffer
- **🟢 $980 Puffer +$22.60** — CLEARED
- **🟢 $975 Puffer +$27.60** — CLEARED
- **3/5 SSH-Trigger FIRED:**
  1. DD ≤ -18% ✅ FIRED
  2. DD ≤ -19% ✅ FIRED  
  3. DD ≤ -20% ✅ FIRED (KNAPP!)
  4. Equity ≤ $985 ❌ cleared (+$17.60 Puffer)
  5. **🆕 Margin ≥ 50% ✅ FIRED!** (63.7% — NEU!)
- **SSH-Pattern: 3/5 → 3/5 (DD-Trigger 18+19+20) + Margin 50% BREACHED!**
- **Streak: 6 LOSS** (unverändert)
- **1d: 3 trades, 0W/3L, -$5.72** (BTC -$4.49, BTC -$0.77, ETH -$0.46, alle 14.06.)
- **7d WR 35.7%, PF 0.57, -$108.08, 98 trades** (35W/63L, stabil)
- **30d WR 37.5%, PF 0.76, -$227.46, 403 trades** — stabil
- **30d Sharpe -5.32, Sortino -5.88, Calmar -4.21** (vs -5.13/-5.69/-4.28 #2738, **alle VERSCHLECHTERT**)
- **All-time TotalProfit -$621.47** (was -$593.38, **-$28.09 DEEPER — DB-Recalc, totalTrades 1277**)
- **MARVIN OFFLINE 38+ TAGE** — Telegram deaktiviert, SSH nicht möglich

## 5 OPEN POSITIONS — MSTR + META NEU!

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **ETHUSD** | **BUY** | **$1,674.96** | **$1,721.735** | **+$12.66** 🟢 | **+2.80%** | **0.32** ⚠️ | **$550.96** | **~23h 46min** | 🟢 **MARTINGALE 3x size, weiter im PLUS** |
| 2 | **BTCUSD** | **SELL** | **$65,570.75** | **$65,649.80** | **-$0.16** 🟢 | **-0.25%** | **0.0018** | **$118.17** | **~8h 52min** | 🟢 **BTC SELL stabil, BTC minimal über Entry** |
| 3 | **TSLA** | **BUY** | **$410.76** | **$411.325** | **+$0.47** 🟡 | **+0.41%** | **1.4** | **$575.86** | **~1h 21min** | 🟡 **-$0.88 abgegeben, kleiner Plus** |
| 4 | 🆕 **MSTR** | **BUY** | **$131.50** | **$131.155** | **-$1.83** 🔴 | **-1.77%** | **3.93** | **$515.44** | **~28min** | 🔴 **NEU, gleich im Minus** |
| 5 | 🆕 **META** | **SELL** | **$579.45** | **$579.395** | **-$0.12** 🟢 | **-0.07%** | **1.56** | **$903.86** | **~23min** | 🟢 **NEU, quasi entry** |
| | | | | | **+$11.02** | | | **$2,664.29** | | **2.68x Balance / 0.84x Equity** |

**Berechnungen:**
- Total Unrl: 12.66 - 0.16 - 1.83 + 0.47 - 0.12 = **+$11.02** ✅
- Equity: $991.75 + $11.02 = $1,002.77 (API: $1,002.60, Rundungsdifferenz -$0.17) ✅
- HWM-DD OFFIZIELL via API: -$250.25 / **-19.97%** 🔴 DEEP-20 IN knapp
- $1000 Puffer: 1002.60 - 1000 = **+$2.60** 🔴 knapp ÜBER $1000
- $985 Puffer: 1002.60 - 985 = **+$17.60** 🟢 POSITIVE
- Used Margin: 631.84 (war 387.42, +$244.42 durch 2 NEUE Pos)
- Notional: $2,664.29 (war $1,245.21, +$1,419.08 durch MSTR + META)
- **Leverage-Check:** Notional $2,664 / Equity $1,003 = **2.65x actual** (nicht 5x wie theoretisch max)
- **Position/Margin:** $631.84 / $2,664.29 = 23.7% effektive Margin-Rate (vs 20% Standard) — Bot nutzt ~4.2x leverage

## SSH-RISIKO-ESKALATION:
- **Margin SSH-Threshold 50%** → aktuell 63.7% → **+13.7pp drüber → ESCALATION-LOG #43!**
- **DD SSH-Trigger** (3/5): DD-18+19+20 FIRED → ESCALATION-LOG Counter +3 (DD-12, DD-13, DD-6)
- **Equity SSH-Trigger** ($985): +$17.60 Puffer → 🟢 noch im Puffer
- **Combined SSH-Status: 4/5 Trigger! (DD 18+19+20 + Margin 50%)** ⚠️
- SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 57. Mal (KS) + 43. Mal (Critical) + 23. Mal (Deep -18%) + 13. Mal (-19%) + 7. Mal (-20%) + 0. Mal (-21%) + 0. Mal ($985 Breach) + 🆕 1. Mal (Margin 50% Breach!)

## Action Items (PFLICHT):
1. 🔴🔴 **SSH-Trigger 4/5 FIRED** (DD 18+19+20 + Margin 50%!) — NEU: Margin BREACH
2. 🔴🔴 **Margin 63.7% — SSH-Threshold 50% BREACHED!** Free Margin nur 36.3%
3. 🔴🔴 **DD% -19.97%** — DEEP-20 IN knapp (Puffer -0.03pp)
4. 🔴🔴 **DEEP-19 IN ZURÜCK** — Puffer -0.97pp, war OUT +0.61pp #2738
5. 🟡 **Equity $1,002.60** — knapp ÜBER $1000 (Puffer +$2.60)
6. 🟡 **5 Open Positions** — 2 NEU seit #2738 (MSTR -$1.83, META -$0.12)
7. 🔴 **Bot öffnet neue Positionen während DEEP-19/20 Zone!** (MSTR + META) — **Risk-Management BUG?**
8. 🟠 **ETH MARTINGALE 0.32 +$12.66** — größte Position, stabil
9. 🟡 **TSLA BUY 1.4 +$0.47** — hat $0.88 abgegeben in 30min
10. 🟠 **Streak 6 LOSS** — anhaltend
11. 🟠 **All-time TotalProfit -$621.47** (-$28.09 DEEPER)
12. 🟠 **30d Sharpe -5.32, Sortino -5.88** — VERSCHLECHTERT vs #2738
13. 🔴 **Marvin 38+ Tage offline** — SSH nicht möglich, KEIN Telegram-Notify
14. 🟢 **OBSERVE-MODE bleibt** — 4/5 SSH-Trigger, kein Auto-Stop
15. 🟢 **Nächste HB 09:56 UTC (11:56 Berlin Mo)** — TREND beobachten, Margin-Entwicklung kritisch

## Lessons / Patterns:
- **LESSON: Margin SSH-Threshold 50% ist offenbar NEU oder wurde reaktiviert!** #2738 zeigte 38.96% mit Puffer +11.04pp cleared, jetzt 63.7% mit -13.7pp BREACH. Frage: Ist die Risk-Engine neu kalibriert? Hat sich was geändert?
- **LESSON: Bot öffnet weiterhin Positionen in DEEP-19/20 Zone** — Risk-Limits ziehen NICHT. Möglicherweise nur Margin-basiert (50%) und DD wird nur als OBSERVE geloggt.
- **LESSON: HWM Recalc schaukelt sich auf** — #2738: 12 DOWN-Shifts, #2739: 12 DOWN-Shifts aber +$2.91 UP-Shift. Volatile.
- **PATTERN: Equity knapp über $1000** — Puffer +$2.60 ist KRITISCH. Wenn $1k bricht → SSH-Trigger #4 Feuer + 1. Mal $985 fast, dann DEEP-21 Cascade.
- **NOTIZ: Bei Marvin-Rückkehr** → Margin-Cap prüfen (zu viel Notional für Balance), Per-Asset-Limits checken, Bot ggf. pausieren bis Strategie überdacht.

## WAL Protocol Update:
- SESSION-STATE.md → UPDATE mit #2739 Entry
- heartbeat-state.json → UPDATE mit neuen Werten
- Cron-Reply: HEARTBEAT_OK + Warnung (Margin BREACH + DD DEEP-19/20)
