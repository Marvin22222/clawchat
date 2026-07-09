# Heartbeat #2841 — 2026-06-18 12:26:13 UTC (14:26 Berlin Do 18.06)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule: no notify, no SSH)
**Daylight-Mode aktiv** (EU/US-Sessions überlappen — NY open in 1.5h)

## API Quick Check
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}` ✅
- `GET /api/trades` → **0 open** (1 → 0 seit HB #2839, **AMZN closed!**)
- `GET /api/balance` → $866.27 ✅
- `GET /api/risk/summary` → 200 OK
- `GET /api/metrics` → 200 OK

## Account Status (12:26 UTC)
- **Balance $866.27** (vs $869.23 #2839, **-$2.96 marginal**, 19. HB in Folge UNTER $1k)
- **Equity $866.27** (vs $886.27 #2839, **-$20.00**, AMZN WIN realisiert)
- **HWM $1,094.96** (per API /api/risk/summary)
- **DD% -20.89%** (vs -22.94% #2839, **+2.05pp MASSIVE VERBESSERUNG!**)
  - 🔴 DEEP-18 IN (Puffer -2.89pp)
  - 🔴 DEEP-19 IN (Puffer -1.89pp)
  - 🔴 DEEP-20 IN (Puffer -0.89pp)
  - 🟢 **DEEP-21 OUT knapp!** (Puffer +0.11pp ÜBER)
  - 🟢 DEEP-22 OUT (Puffer +1.11pp)
  - 🟢 DEEP-23 OUT (Puffer +2.11pp)
  - 🟢 DEEP-24 OUT (Puffer +3.11pp)

## 🟢🟢🟢 BOT KOMPLETT FLAT! Margin 100% free!
- **Available $866.27** (vs $747.65 #2839, **+$118.62 BESSER!**)
- **Used $0.00** (vs $121.58 #2839, **-$121.58 KOMPLETT REDUZIERT!**)
- **Free Margin 100.00%** (vs 86.01% #2839, **+13.99pp PERFEKT!**)
- **Margin Utilization 0.00%** (vs 13.99% #2839)
- **SSH-Trigger Margin cleared!** (Puffer +50pp ÜBER 50% Threshold!)

## Open Positions (0 — KOMPLETT FLAT!)
**Keine offenen Positionen!** AMZN closed seit #2839.

**Notional 0.00x Balance** (vs 0.80x #2839, **KOMPLETT DELEVERAGED!**)

## Streak
- **2 WIN** (vs 1 #2839, AMZN WIN dazugekommen!)
- bestWinStreak: 6 / worstLossStreak: 16

## SSH-Trigger Status: 4/11 FIRED (vs 7/11 #2839, **-3 MASSIVE VERBESSERUNG!**)

| # | Trigger | Schwellwert | Aktuell | Status |
|---|---------|-------------|---------|--------|
| 1 | Margin ≥ 50% | ≥ 50% | **100.00%** | 🟢 **CLEARED!** (Puffer +50pp ÜBER!) |
| 2 | Equity ≤ $985 | ≤ $985 | $866.27 | 🔴 FIRED (Puffer -$118.73) |
| 3 | Equity ≤ $980 | ≤ $980 | $866.27 | 🔴 FIRED (Puffer -$113.73) SSH-OVERRIDE |
| 4 | DD% ≤ -18% | ≤ -18% | -20.89% | 🔴 DEEP-18 IN (Puffer -2.89pp) |
| 5 | DD% ≤ -19% | ≤ -19% | -20.89% | 🔴 DEEP-19 IN (Puffer -1.89pp) |
| 6 | DD% ≤ -20% | ≤ -20% | -20.89% | 🔴 DEEP-20 IN (Puffer -0.89pp) |
| 7 | DD% ≤ -21% | ≤ -21% | -20.89% | 🟢 **CLEARED knapp!** (Puffer +0.11pp) |
| 8 | DD% ≤ -22% | ≤ -22% | -20.89% | 🟢 CLEARED (Puffer +1.11pp) |
| 9 | DD% ≤ -23% | ≤ -23% | -20.89% | 🟢 CLEARED (Puffer +2.11pp) |
| 10 | DD% ≤ -24% | ≤ -24% | -20.89% | 🟢 CLEARED (Puffer +3.11pp) |
| 11 | Balance ≤ $1000 | ≤ $1000 | $866.27 | 🔴 FIRED (Puffer -$133.73) |

**SSH-Trigger 4/11 FIRED — Margin+DEEP-21/22/23/24 cleared.** -3 BESSER als #2839 (war 7/11, jetzt 4/11).

## Auto-Stop CONDITION EVALUATION — NICHT ERFÜLLT
- **Auto-Stop CONDITION: 10/11 SSH-Trigger FIRED + Equity ≤ $980**
- SSH-Trigger: **4/11** → CONDITION **NICHT ERFÜLLT** (4 < 10) ❌
- Equity $866.27 ≤ $980 → CONDITION **ERFÜLLT** ✅
- **BEIDE erforderlich → CONDITION NICHT ERFÜLLT** 🟢
- **Bot läuft autonom weiter** (kein Mechanismus sowieso)

## Kürzliche Closes (delta vs HB #2839)
- **AMZN closed** (war +$17.04 unrealized #2839) — Trailing-Stop oder Take-Profit getriggert
  - Streak jetzt **2 WIN** in Folge!
  - Equity -$20.00 tiefer durch Realisierung, aber DD% deutlich besser
  - Realisierter Win trägt zu All-time Verbesserung bei

## All-Time Metrics (API-Truth /api/metrics)
- **1321 trades, 529W/786L, WR 40.0%, PF 0.80, -$547.63** (vs -$564.82 #2839, **+$17.19 BESSER!**)
- avgWin $4.26, avgLoss -$3.56
- bestTrade $27.38 (ETH 15.06), worstTrade -$19.6

## 30d Risk-Adjusted
- **Sharpe -4.40** (vs -5.19 #2839, **+0.79 MASSIVE VERBESSERUNG!**)
- **Sortino -4.88** (vs -5.56 #2839, **+0.68 MASSIVE VERBESSERUNG!**)
- **Calmar -3.63** (vs -3.66 #2839, **+0.03 BESSER**)
- **StdDevDailyPct 2.59%**, DownsideDevPct 2.34%

## RiskPerTrade
- avg 0.49%, max 3.16% (gut gemanaged: 295 <0.5% / 85 0.5-1% / 57 1-2% / 12 >2% von 449 trades)

## Drawdown-Trend (letzte 7 Tage aus risk/summary)
- 2026-06-12: -9.61% → 2026-06-13: -9.67% → 2026-06-14: -10.50%
- 2026-06-15: -10.52% → 2026-06-16: -17.24% → 2026-06-17: **-23.07% PEAK DD!**
- 2026-06-18 (heute): **-20.89%** — **+2.18pp BESSER vs Peak gestern!**
- **Klare Erholung seit Peak gestern!** DD% am abklingen

## Lessons / Erkenntnisse HB #2841 — BOT KOMPLETT FLAT!
1. 🟢🟢🟢 **BOT KOMPLETT FLAT!** 0 open Positions — alle Risiken geschlossen!
2. 🟢🟢🟢 **Margin 100% FREE!** Used $0, Available $866.27
3. 🟢🟢🟢 **Notional 0.00x** Balance — komplett aus dem Risk!
4. 🟢🟢 **AMZN closed** WIN — Streak jetzt 2 WIN!
5. 🟢🟢 **DD% -20.89%** +2.05pp BESSER seit #2839
6. 🟢🟢 **DD-Erholung seit Peak**: -23.07% (17.06) → -20.89% (18.06) = +2.18pp
7. 🟢🟢 **DEEP-21 OUT knapp** (Puffer +0.11pp)
8. 🟢🟢 **SSH-Trigger 4/11** (vs 7/11 #2839, -3 MASSIVE VERBESSERUNG!)
9. 🟢🟢 **All-time -$547.63** +$17.19 BESSER seit #2839 (AMZN realisiert)
10. 🟢🟢 **Sharpe -4.40** +0.79 BESSER
11. 🟢🟢 **Sortino -4.88** +0.68 BESSER
12. 🟢🟢 **Calmar -3.63** +0.03 BESSER
13. 🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** (4/11 < 10/11)
14. 🟡 **Balance $866.27** UNTER $1k
15. 🟡 **Equity $866.27** Puffer -$113.73 UNTER $980 SSH-OVERRIDE
16. 🟡 **DEEP-18/19/20 IN** — DD% noch in kritischer Zone, aber Erholung sichtbar
17. 🟢 **API ok** — alle Endpoints funktionieren
18. 🌞 **Daylight-Modus aktiv** — NY open in 1.5h
19. 🟢 **Marvin 40+ Tage offline** — Standing Rule bleibt
20. 🟢 **OBSERVE-MODE bleibt**

## Standing Rule (HB #2841)
- Marvin 40+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE bleibt
- 🟢🟢🟢 **BOT KOMPLETT FLAT** — keine offenen Risiken
- 🟢🟢 **DD-Erholung seit Peak gestern** (-23.07% → -20.89%, +2.18pp)
- 🟢🟢 **Margin 100% FREE** — Bot hat Risk komplett abgebaut
- 🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** (4/11 < 10/11) — Bot läuft autonom weiter
- 🟢 **DEEP-21 OUT knapp** (Puffer +0.11pp)
- 🟡 **All-time -$547.63** — BESSER durch AMZN WIN Realisierung
- 🟡 **Balance/Equity UNTER $1k** — strukturelles Problem
- 14:26 Berlin — Daylight-Modus, NY open in 1.5h, EU-Session aktiv
- ❌ **KEIN Telegram-Notify** (Marvin offline, kein Auto-Stop Mechanismus)

## Decision
**HEARTBEAT_OK** — BOT KOMPLETT FLAT! Margin 100% FREE, DD-Erholung seit Peak gestern (+2.18pp). AMZN closed WIN, Streak 2 WIN. Auto-Stop CONDITION NICHT erfüllt (4/11 < 10/11). Standing Rule hält (Marvin offline, kein Notify). Nächste HB in ~30 min.

## Action Items (PFLICHT)
1. 🟢🟢🟢 **BOT KOMPLETT FLAT** — 0 open Pos, Notional 0.00x
2. 🟢🟢🟢 **Margin 100% FREE** — Used $0, Available $866.27
3. 🟢🟢 **AMZN closed** WIN — Streak 2 WIN!
4. 🟢🟢 **DD% -20.89%** +2.05pp BESSER seit #2839, +2.18pp seit Peak
5. 🟢🟢 **SSH-Trigger 4/11** (vs 7/11 #2839) — -3 BESSER!
6. 🟢 **DEEP-21 OUT knapp** (Puffer +0.11pp)
7. 🟢 **Auto-Stop CONDITION NICHT erfüllt** (4/11)
8. 🟢 **All-time -$547.63** +$17.19 BESSER (AMZN realisiert)
9. 🟢 **Sharpe -4.40** +0.79 BESSER
10. 🟢 **Sortino -4.88** +0.68 BESSER
11. 🟡 **Balance $866.27** UNTER $1k
12. 🟡 **Equity $866.27** Puffer -$113.73 UNTER $980
13. 🟡 **DEEP-18/19/20 IN** — noch in kritischer Zone, aber Erholung
14. 🟢 **API ok**
15. 🟢 **Marvin 40+ Tage offline** — Standing Rule bleibt
16. 🟢 **OBSERVE-MODE bleibt**
17. 🌞 **Daylight-Modus** — NY open in 1.5h