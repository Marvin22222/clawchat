# HB #3095 — 2026-06-22 08:26 UTC (10:26 Berlin Mo)

## ⚠️ BIG SHIFT: 2 → 6 Open Positions in 60 min

### Trading-Bot Status
- **Balance:** $857.79 (vs $864.92 @ #3094 = -$7.13 in 1h)
- **Open Pos:** **6** (was 2, +4 NEU in Burst 08:00:21-08:01:05 UTC)
- **Max allowed:** 8 (75% ausgelastet)
- **Net unrealized:** **-$8.78**

### Position Details
| Symbol | Dir | Entry | Current | PnL | % | Age |
|--------|-----|-------|---------|-----|---|-----|
| BTCUSD | BUY | 64437.10 | 64190.25 | -$0.47 | -0.73% | 6h 52min |
| ETHUSD | SELL | 1728.52 | 1746.045 | -$1.19 | -1.86% | 4h 21min |
| NVDA | BUY | 210.08 | 209.265 | -$2.36 | -1.94% | 26 min |
| AMD | BUY | 538.83 | 537.71 | -$1.46 | -1.16% | 25 min |
| AMZN | BUY | 243.05 | 242.445 | -$1.84 | -1.40% | 25 min |
| META | BUY | 576.19 | 575.145 | -$1.46 | -1.09% | 24 min |

### 4-Position BURST (08:00:21 - 08:01:05 UTC, ~45 Sek Spread)
- NVDA, AMD, AMZN, META — alle BUY
- Tech-Stocks Signal fired — alle direkt im Moneymodus-Verlust
- Entry-Spread: 44 Sekunden — typisches Strategy-Trigger-Pattern

### Total Exposure (Nominal)
- BTC: 0.002 × $64,190 = $128
- ETH: 0.074 × $1,746 = $129
- NVDA: 2.9 × $209.27 = $607
- AMD: 1.17 × $537.71 = $629
- AMZN: 2.7 × $242.45 = $655
- META: 1.16 × $575.15 = $667
- **Total Nominal: ~$2,815** vs Balance $857 → **Leverage ~3.3x**

### 24h Closed
- 2 trades: ETH +$1.28, BTC -$0.96, Net +$0.32, PF 1.33 ✅

### All-Time
- 1243 trades, 40.0% WR, PF 0.79, totalProfit -$551.86

### Risk Assessment
- Unrealized -$8.78 = -1.02% of balance (manageable)
- 6/8 Positions = 75% capacity used
- Tech-Stocks alle rot — Spread-Risk wenn sie zusammen crashen
- BTC/ETH weiter im Minus seit gestern

### SSH-ESCALATION Status (unverändert)
- 10/11 Trigger FIRED, DD-Trigger mehrfach ÜBERSCHRITTEN
- Auto-Stop Mechanismus existiert nicht
- Realität: 6 Open Pos, ~$2.8k Exposure, $-8.78 unrealized
- OBSERVE-MODE läuft weiter

### Marvin Status
- 10:26 Berlin Mo Vormittag
- Wahrscheinlich auf Arbeit (8:30+ lt. USER.md)
- 40+ Tage offline → OBSERVE-MODE, kein Notify
- Falls er abends reinschaut: SESSION-STATE + Memory Files zeigen alles

### Decision
- **HEARTBEAT_OK** ✅
- Kein Notify — Position-Burst ist im Strategy-Scope
- Nächster HB in ~30min
- Falls PnL > -$50 oder DD > -30%: Notify-Trigger

### Lessons
- 4-Burst in <60s = typisches Strategy-Signal (nicht random)
- Tech-Stocks BUY-Burst bei rotem Markt = riskant aber im Strategy-Rahmen
- Beobachten ob Stops greifen
