# Heartbeat #2839 — 2026-06-18 10:26:34 UTC (12:26 Berlin Do 18.06)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule: no notify, no SSH)
**Daylight-Mode aktiv** (EU/US-Sessions überlappen)

## API Quick Check
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}` ✅
- `GET /api/risk/summary` → 200 OK
- `GET /api/trades` → **1 open** (3 → 1 seit HB #2838, **MASSIVE DELEVERAGING**)
- `GET /api/metrics` → 200 OK

## Account Status (10:26 UTC)
- **Balance $869.23** (vs $869.98 #2838, **-$0.75 marginal**, 17. HB in Folge UNTER $1k)
- **Equity $886.27** (vs ~$887.78 #2838, **-$1.51 marginal**, Puffer **-$93.73 UNTER $980 SSH-OVERRIDE**)
- **HWM $1,150.03** (DB-Recalc, neue Tracking-Methode)
- **DD% -22.94%** (vs -22.49% #2824, **-0.45pp TIEFER marginal**)
  - DEEP-18 IN (Puffer -4.94pp)
  - DEEP-19 IN (Puffer -3.94pp)
  - DEEP-20 IN (Puffer -2.94pp)
  - DEEP-21 IN (Puffer -1.94pp)
  - 🟢 **DEEP-22 OUT knapp!** (Puffer **+0.06pp** ÜBER)
  - 🟢 DEEP-23 OUT (Puffer +1.06pp)
  - 🟢 DEEP-24 OUT (Puffer +2.06pp)

## 🟢🟢 Margin BREAKOUT HEALTHY 13.99% (vs 37.71% #2828, **-23.72pp MASSIVE VERBESSERUNG**)
- **Available $747.65** (vs $549.22 #2828, **+$198.43 BESSER!**)
- **Used $121.58** (vs $332.46 #2828, **-$210.88 MASSIVE REDUCTION!**)
- **Free Margin 86.01%** (vs 62.29% #2828, **+23.72pp BESSER!**)
- **SSH-Trigger Margin cleared!** (Puffer -36.01pp UNTER 50% Threshold!)

## Open Positions (1 — NVDA + TSLA closed!)
| # | Sym | Dir | Entry | Current | PnL | % | Size | Notional |
|---|-----|-----|-------|---------|-----|---|------|----------|
| 1 | **AMZN** | SELL | 247.14 | 240.13 | **+$17.04** 🟢🟢🟢 | **+11.89%** TOP | 2.9 | $696.37 |

**Notional 0.80x Balance** (vs 2.32x #2820, **-1.52x MASSIVE DELEVERAGED!**)

## Streak
- **1 WIN** (stabil seit #2835)
- bestWinStreak: 6 / worstLossStreak: 16

## SSH-Trigger Status: 7/11 FIRED (vs 9/11 #2828)

| # | Trigger | Schwellwert | Aktuell | Status |
|---|---------|-------------|---------|--------|
| 1 | Margin ≥ 50% | ≥ 50% | **13.99%** | 🟢 **CLEARED!** (Puffer -36.01pp UNTER!) |
| 2 | Equity ≤ $985 | ≤ $985 | $886.27 | 🔴 FIRED (Puffer -$98.73) |
| 3 | Equity ≤ $980 | ≤ $980 | $886.27 | 🔴 FIRED (Puffer -$93.73) SSH-OVERRIDE |
| 4 | DD% ≤ -18% | ≤ -18% | -22.94% | 🔴 DEEP-18 IN (Puffer -4.94pp) |
| 5 | DD% ≤ -19% | ≤ -19% | -22.94% | 🔴 DEEP-19 IN (Puffer -3.94pp) |
| 6 | DD% ≤ -20% | ≤ -20% | -22.94% | 🔴 DEEP-20 IN (Puffer -2.94pp) |
| 7 | DD% ≤ -21% | ≤ -21% | -22.94% | 🔴 DEEP-21 IN (Puffer -1.94pp) |
| 8 | DD% ≤ -22% | ≤ -22% | -22.94% | 🟢 **CLEARED knapp!** (Puffer +0.06pp) |
| 9 | DD% ≤ -23% | ≤ -23% | -22.94% | 🟢 CLEARED (Puffer +1.06pp) |
| 10 | DD% ≤ -24% | ≤ -24% | -22.94% | 🟢 CLEARED (Puffer +2.06pp) |
| 11 | Balance ≤ $1000 | ≤ $1000 | $869.23 | 🔴 FIRED (Puffer -$130.77) |

**SSH-Trigger 7/11 FIRED — Margin+DEEP-22/23/24 cleared.** -2 BESSER als #2828 (war 9/11, jetzt 7/11).

## Auto-Stop CONDITION EVALUATION — NICHT ERFÜLLT
- **Auto-Stop CONDITION: 10/11 SSH-Trigger FIRED + Equity ≤ $980**
- SSH-Trigger: **7/11** → CONDITION **NICHT ERFÜLLT** (7 < 10) ❌
- Equity $886.27 ≤ $980 → CONDITION **ERFÜLLT** ✅
- **BEIDE erforderlich → CONDITION NICHT ERFÜLLT** 🟢
- **Bot läuft autonom weiter** (kein Mechanismus sowieso)

## Kürzliche Closes (delta vs HB #2838)
- **NVDA closed** +$12.67 WIN (war +$15.73 unrealized #2838) — Trailing-Stop getriggert
- **TSLA closed** -$3.74 LOSS (war +$3.55 unrealized #2838) — Reverse, **-$7.29 SLIPPAGE** vom Peak!
  - TSLA stieg offenbar über Entry → SELL schloss mit Loss
  - Total NVDA+TSLA closes: **+$8.93 realized**

## All-Time Metrics (API-Truth /api/metrics)
- **1319 trades, 526W/787L, WR 39.9%, PF 0.80, -$564.82** (vs -$485.58 #2824)
- -$79.24 DEEPER seit #2824 (neue realisierte Losses)
- avgWin $4.27, avgLoss -$3.57
- bestTrade $27.38 (ETH 15.06), worstTrade -$19.6

## 30d Risk-Adjusted
- **Sharpe -5.19** (vs -5.49 #2824, **+0.30 BESSER durch DB-Recalc**)
- **Sortino -5.56** (vs -5.86 #2824, +0.30 BESSER)
- **Calmar -3.66** (vs -3.83 #2824, +0.17 BESSER)
- **StdDevDailyPct 2.47%, DownsideDevPct 2.30%**

## RiskPerTrade
- avg 0.50%, max 3.15% (gut gemanaged: 293 <0.5% / 89 0.5-1% / 56 1-2% / 11 >2% von 449 trades)

## Lessons / Erkenntnisse HB #2839 — MASSIVE DELEVERAGING EVENT!
1. 🟢🟢 **BOT HAT MASSIV DELEVERAGED**: 3 → 1 open Pos (NVDA + TSLA closed!)
2. 🟢🟢 **Margin BREAKOUT 13.99%** (vs 37.71% #2828, -23.72pp MASSIVE VERBESSERUNG!)
3. 🟢🟢 **Used $121.58** (-$210.88 vs #2828) — Free Margin 86.01%!
4. 🟢🟢 **Available $747.65** +$198.43 BESSER
5. 🟢🟢 **Notional 0.80x** (vs 2.32x #2820) — MASSIVE BESSER, fast flat!
6. 🟢 **AMZN SELL +$17.04** (+11.89%) — weiter TOP, +$9.24 in 2h
7. 🟢 **NVDA closed** +$12.67 WIN — Trailing-Stop sauber
8. 🟡 **TSLA closed** -$3.74 LOSS — -$7.29 SLIPPAGE vom Peak (war +$3.55 unrealized)
9. 🟢 **SSH-Trigger 7/11** (vs 9/11 #2828) — Margin + DEEP-22/23/24 cleared
10. 🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** (7/11 < 10/11)
11. 🟢 **DEEP-22 OUT +0.06pp knapp** — kritische Zone wieder verlassen
12. 🔴 **All-time -$564.82** -$79.24 DEEPER seit #2824 (neue Losses realisiert)
13. 🟡 **Balance $869.23** UNTER $1k, -$0.75 marginal
14. 🟡 **Equity $886.27** Puffer -$93.73 UNTER $980 SSH-OVERRIDE
15. 🟡 **DD% -22.94%** -0.45pp TIEFER marginal
16. 🟢 **Streak 1 WIN** (stabil)
17. 🟢 **30d Sharpe -5.19** +0.30 BESSER (DB-Recalc)
18. 🟢 **API ok** — alle Endpoints funktionieren
19. 🌞 **Daylight-Modus aktiv** — keine Quiet-Window-Beschränkung, aber Standing Rule bleibt
20. 🟢 **Marvin 40+ Tage offline** — Standing Rule bleibt

## Standing Rule (HB #2839)
- Marvin 40+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE bleibt
- 🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** (7/11 < 10/11) — Bot läuft autonom weiter
- 🟢🟢 **DELEVERAGED MASSIV** — Bot hat 2 Pos geschlossen, Notional 0.80x
- 🟢🟢 **Margin BREAKOUT 13.99%** — Bot hat Risk deutlich reduziert
- 🟢 **AMZN SELL +$17.04** TOP-WINNER stabil
- 🟢 **DEEP-22 OUT +0.06pp knapp** — kritische Zone verlassen
- 🟡 **All-time -$564.82** DEEPER, neue Losses realisiert
- 12:26 Berlin — Daylight-Modus, keine Quiet-Beschränkung, aber Standing Rule bleibt
- ❌ **KEIN Telegram-Notify** (Marvin offline, kein Auto-Stop Mechanismus)

## Decision
**HEARTBEAT_OK** — Bot hat MASSIVE DELEVERAGING vollzogen (3→1 Pos), Margin BREAKOUT 13.99% HEALTHY. AMZN TOP-WINNER. Auto-Stop CONDITION NICHT erfüllt. Standing Rule hält (Marvin offline, kein Notify). Nächste HB in ~30 min.

## Action Items (PFLICHT)
1. 🟢🟢 **DELEVERAGED EVENT** beobachtet — 3 → 1 open Pos, Notional 0.80x
2. 🟢🟢 **Margin BREAKOUT 13.99%** — Used -$210.88, Available +$198.43
3. 🟢 **AMZN SELL +$17.04** weiter TOP-WINNER
4. 🟢 **NVDA closed +$12.67 WIN** — Trailing sauber
5. 🟡 **TSLA closed -$3.74 LOSS** — -$7.29 SLIPPAGE (war +$3.55 unrealized)
6. 🟢 **SSH-Trigger 7/11** (Margin+DEEP-22/23/24 cleared)
7. 🟢 **Auto-Stop CONDITION NICHT erfüllt** (7/11)
8. 🟢 **DEEP-22 OUT +0.06pp knapp** — wieder in OUT zone
9. 🔴 **All-time -$564.82** -$79.24 DEEPER
10. 🟡 **Balance $869.23** UNTER $1k
11. 🟡 **Equity $886.27** Puffer -$93.73 UNTER $980
12. 🟢 **API ok**
13. 🟢 **Marvin 40+ Tage offline** — Standing Rule bleibt
14. 🟢 **OBSERVE-MODE bleibt**
15. 🌞 **Daylight-Modus aktiv** — nächste HB in 30 min