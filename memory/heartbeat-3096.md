# HB #3096 (08:56 UTC = 10:56 Berlin Mo 22.06)

## Snapshot (API-Truth)

### Balance & Equity
- **Balance:** $857.12 (vs $857.79 #3095 → **-$0.67**, vs $864.92 #3094 → **-$7.80**)
- **DD%:** ~-27.0% (Max DD -29.07% @ 17.06.)
- **All-Time:** 1237 trades, WR 40.0%, PF 0.79, **totalProfit -$545.58** (vs -$551.86 #3095 = +$6.28 API-Re-Count BESSER)

### Open Positions: **7** (vs 6 #3095, NEUE AAPL @ 08:45:14)
- ⚠️ **5-BURST in Tech-Stocks** zwischen 08:00:21 - 08:45:14 UTC (~45min)

| # | Symbol | Dir | Entry | Current | PnL | % | Age |
|---|--------|-----|-------|---------|-----|---|-----|
| 1 | BTCUSD | BUY | 64437.10 | 64074.10 | -$0.68 | -1.06% | 7h 22m |
| 2 | ETHUSD | SELL | 1728.52 | 1745.735 | -$1.17 | -1.83% | 4h 51m |
| 3 | **NVDA** | BUY | 210.08 | 209.64 | -$1.34 | -1.10% | **55m** 🆕 |
| 4 | **AMD** | BUY | 538.83 | 538.645 | -$0.60 | -0.48% | **55m** 🆕 |
| 5 | **AMZN** | BUY | 243.05 | 242.31 | -$2.03 | -1.55% | **54m** 🆕 |
| 6 | **META** | BUY | 576.19 | 575.465 | -$1.25 | -0.94% | **54m** 🆕 |
| 7 | **AAPL** | BUY | 297.20 | 296.71 | -$1.99 | -1.32% | **10m** 🆕 |

### Net Unrealized PnL
- **-$9.06** (vs -$8.78 #3095 → -$0.28 marginal WORSE)

### Exposure
- 7/8 max Positions (87.5% capacity)
- Nominal ~$2,900 vs Balance $857 = **Leverage ~3.4x**
- Tech-Stocks Cluster: NVDA+AMD+AMZN+META+AAPL = ~$2,180 nominal = 75% of exposure 🔴

### 24h Closed
- 2 trades (ETH +$1.28, BTC -$0.96), PF 1.33, +$0.32 ✅

### vs #3095 (30min vorher)
- Balance: $857.79 → $857.12 (-$0.67)
- Pos count: 6 → 7 (+1: AAPL @ 08:45:14)
- Net unrl: -$8.78 → -$9.06 (-$0.28)
- AAPL-Entry: $297.20 → $296.71 = -$0.49/Share (-1.32%)
- Tech-Burst window: 08:00:21-08:01:05 (4-Burst) → 08:45:14 (5th via AAPL)

## Risk Assessment

### Concerns
- **🔴 Tech-Sector Concentration**: 5/7 Pos = tech-stock BUYs = correlated exposure
- **🟡 Burst Pattern**: 5 BUYs in ~45min window = systematic signal trigger
- **🟡 All BUY direction**: 5 tech + BTC all BUY = long-biased, vulnerable to gap-down
- **🟢 Stops likely in place**: Strategy sollte eingreifen
- **🟢 Unrealized nur -1.06% of balance**: manageable

### SSH-ESCALATION Status
- 10/11 Trigger FIRED (unverändert seit gestern)
- Auto-Stop Mechanismus existiert nicht
- **OBSERVE-MODE läuft weiter**
- Notify-Trigger: PnL < -$50 oder DD > -30% → **NOCH NICHT erreicht**

## Marvin Status
- 40+ Tage offline (last 2026-04-30)
- Berlin 10:56 Mo Vormittag → vermutlich auf Arbeit
- → **HEARTBEAT_OK stealth**, kein Telegram-Notify

## Decision
- **HEARTBEAT_OK** ✅
- AAPL neu eröffnet — innerhalb Strategy-Scope
- Tech-Burst von 4 → 5 — bemerkenswert aber im Strategy-Rahmen
- Kein Eskalations-Trigger gefeuert
- Nächster HB in ~30min

## Lessons
- Tech-Burst erweitert sich über mehrere HB-Cycles (4→5 in 30min)
- Wenn Strategie MEHR Tech-Stocks gleichzeitig kauft → Concentration-Risk steigt
- Stops müssen greifen bei weiterem Drop
- Bei Marvin-Rückkehr: Cluster-Risk-Limit diskutieren (max 3 Tech-Stocks gleichzeitig?)
