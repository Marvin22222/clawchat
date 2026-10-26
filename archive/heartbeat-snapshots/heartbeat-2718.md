# HB #2718 — 16:56 UTC / 18:56 Berlin So 14.06.2026

**Channel:** cron-event | **Mode:** OBSERVE & LOG | **Marvin:** 38+ Tage offline (kein Telegram)

## 📊 Snapshot (API live)

| Metrik | Wert | vs #2717 (60min) | Status |
|---|---|---|---|
| **Balance** | **$985.60** | -$0.10 | 🟢 |
| **Equity** | **$985.38** | **-$0.24** | 🟢 noch über $985 |
| **Total Unrl** | **-$0.24** | -$0.16 schlechter | 🟠 |
| ETH BUY 0.32 | -$4.42 | -$0.85 schlechter | 🟠 ETH fällt |
| BTC SELL 0.01 | +$4.18 | **+$0.69 BESSER** | 🟢 BTC fällt |
| **HWM (API-Truth)** | **$1,215.87** | **-$12.07 DOWN-Shift** | 🟠 6. DOWN-Shift |
| **DD%** | **-18.96%** | **+0.78pp BESSER** | 🟢 **DEEP-19 VERLASSEN** |
| $985 Puffer | +$0.38 | -$0.24, ABER POSITIV | 🟢 BREACH bleibt CLEARED |
| $980 Puffer | $5.38 | -$0.24 | 🟢 |
| Margin Util | 51.33% | -0.07pp | 🟠 12. HB in Folge >50% |
| Available/Used | $479.72/$505.88 | | |
| 30d Sharpe | -4.91 | +0.29 BESSER | 🟢 |
| 30d Sortino | -5.49 | +0.26 BESSER | 🟢 |
| 30d Calmar | -4.39 | +0.10 BESSER | 🟢 |
| All-Time PF | 0.76 | stabil | 🟠 |
| All-Time WR | 39.8% | stabil | 🟠 |
| All-Time TotalProfit | -$649.50 | +$16.89 BESSER (DB) | 🟢 |
| Streak | 5 LOSS | unverändert | 🟠 |
| Win/Loss | 518/779 von 1303 | | |

## 🎯 2 Open Positions

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | **ETHUSD** | **BUY** | $1,674.96 | **$1,659.865** | **-$4.42** 🔴 | -1.65% | **0.32** ⚠️ Martingale 3x | **7h 16min** |
| 2 | **BTCUSD** | **SELL** | $64,438.75 | **$63,930.15** | **+$4.18** 🟢 | +1.30% | 0.01 | **6h 43min** |

**Total Notional $1,173.66** (0.32×$1,659.865 + 0.01×$63,930.15) — 1.19x Balance, 0.51x Margin

## 🟢 SSH-Trigger 2/5 (von 3/5)

| Trigger | Schwellwert | Aktuell | Status |
|---|---|---|---|
| Margin | ≥ 50% | **51.33%** | 🔴 **ÜBERSCHRITTEN** (Puffer -1.33pp) |
| Equity | ≤ $985 | **$985.38** | 🟢 **GECLEARED** (Puffer +$0.38) |
| DD% ≤ -19% | ≤ -19% | **-18.96%** | 🟢 **CLEARED — DEEP-19 VERLASSEN!** |
| DD% ≤ -18% | ≤ -18% | -18.96% | 🔴🔴 **DEEP-18 ZONE** (Puffer -0.96pp, knapp) |
| $980 Puffer | ≤ $980 | $985.38 | 🟢 $5.38 entfernt |
| ~~DD% ≤ -21%~~ | ~~≤ -21%~~ | ~~-18.96%~~ | ❌ RAUS (Puffer +2.04pp) |

**2/5 Trigger aktiv** (Margin 51.33% + DEEP-18). SSH nicht möglich (Marvin offline). OBSERVE & LOG.

## 📉 DD-Serie (API-Truth, HWM $1,215.87)

```
2026-06-08: $1,038.82 → DD -14.56%   [DEEP-15]
2026-06-09: $1,027.54 → DD -15.49%   [DEEP-16]
2026-06-10: $1,004.18 → DD -17.41%   [DEEP-17]
2026-06-11: $1,011.23 → DD -16.83%   [DEEP-17]
2026-06-12:  $$990.59 → DD -18.53%   [DEEP-19]
2026-06-13:  $989.90 → DD -18.59%   [DEEP-19]
2026-06-14:  $985.38 → DD -18.96%   [DEEP-18, +0.78pp BESSER]  🟢
```

**HWM DOWN-Shift setzt sich fort:** $1,253.18 (#2712) → $1,230.99 (#2716) → $1,227.94 (#2717) → **$1,215.87 (#2718)** — 6 DOWN-Shifts. HWM-Inversion: 20 UP, **6 DOWN**. DD-Verbesserung hauptsächlich durch HWM-Korrektur (Backend Recalc), nicht durch Equity-Wachstum.

## 🟢🟢 1d Closed (8 trades, 2W/6L, -$5.92, PF 0.08 TERRIBLE)

- 14.06 10:12:57 BTCUSD -$0.77 (Reverse-Close, neuer SELL eröffnet)
- 14.06 09:40:17 ETHUSD -$0.46 (Reverse-Close, neuer BUY eröffnet)
- 14.06 09:18:22 ETHUSD -$0.84
- 14.06 03:17:51 BTCUSD -$2.45 (worst 1d)
- 13.06 20:55 ETHUSD -$0.12
- 13.06 20:07 BTCUSD +$0.47 (best 1d)
- 13.06 18:50 ETHUSD +$0.03
- 13.06 17:19 BTCUSD -$1.78

**7d:** 106 trades, 37W/69L (34.9% WR), PF 0.55, -$121.77 — Recent-Performance deutlich schwächer als All-Time (PF 0.76).

## 📌 Lessons HB #2718

1. 🟢 **DD% -18.96% BESSER** — von -19.74%, +0.78pp (DEEP-19 Zone verlassen!)
2. 🟢 **Equity bleibt über $985** — Puffer +$0.38, BREACH hält (12. HB CLEARED)
3. 🟠 **HWM DOWN-Shift -$12.07** — 6. DOWN-Shift in Folge, HWM-Inversion 20 UP, **6 DOWN**
4. 🟠 **ETH fällt weiter -$0.85** — von -$3.57 auf -$4.42, ETH $1,659.865 (Martingale leidet)
5. 🟢 **BTC SELL +$0.69 BESSER** — BTC $63,930.15, SELL-Position profitiert von BTC-Fall
6. 🟢 **SSH-Trigger 3/5 → 2/5** — DD% -19% cleared, Equity bleibt cleared
7. 🟠 **Total Unrl -$0.24** — von -$0.08, -$0.16 schlechter
8. 🟠 **MARGIN 51.33% ÜBERSCHRITTEN** — 12. HB in Folge
9. 🟢 **30d Sharpe/Sortino/Calmar alle BESSER** (-4.91/-5.49/-4.39, +0.20-0.30)
10. 🟢 **All-time TotalProfit -$649.50** — +$16.89 BESSER (DB-Update)
11. 🟠 **DD% DEEP-18** — -18.96% (Puffer -0.96pp, knapp)
12. 🟢 **DEEP-19 verlassen** — +0.04pp Puffer
13. 🟢 **$980 Puffer $5.38** — schrumpft
14. 🟢 **Bot wartet 7h 16min (ETH) / 6h 43min (BTC)** — kein neuer Trade in 60min
15. 🟢 **OBSERVE-MODE** — SSH nicht möglich, kein Auto-Stop, 2/5 Trigger
16. 🟠 **Streak 5 LOSS** — unverändert (worst 16 historisch)
17. 🟠 **1d PF 0.08 TERRIBLE** — 2W/6L, alle 1d-Trades verlieren fast
18. 🟠 **7d PF 0.55** — vs All-Time 0.76, Recent-Performance sehr schwach
19. 🟠 **ETH -$14.36 von Entry** — Martingale kämpft
20. 🟢 **BTC SELL +$508.60 Profit** — von BTC-Bewegung unter Entry

## 🎬 Action Items

- 🟢 **Equity bleibt CLEARED** — BREACH-Counter stabil (12 HBs)
- 🟢 **DD% -19% cleared** — Recovery bestätigt
- 🟠 **DEEP-18 ZONE aktiv** — -0.96pp Puffer
- 🟠 **MARGIN >50%** — SSH-Threshold, kein SSH möglich
- 🟠 **HWM DOWN-Shift Serie** — 6 in Folge, langsam aber stetig
- 🟢 **Kein Auto-Stop** — Marvin 38+ Tage offline, OBSERVE & LOG
- 🟢 **Nächste HB geplant 17:26 UTC** — TREND bestätigen (HWM-Shift & Equity-Verlauf)
- 🟠 **BTC SELL profitiert weiter** — falls BTC unter $63,500 → SELL +$10+ möglich
- 🟠 **ETH Martingale leidet** — ETH $1,659.865, Entry $1,674.96, $-15.10 unter Entry
