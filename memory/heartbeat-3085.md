# HB #3085 — 01:56 UTC (03:56 Berlin Mo)

## Trading Bot Status (API-Truth)

- Service: `ok` ✅
- Balance: **$867.52** (vs $868.00 letzte HB = **-$0.48**)
- **2 Open Positions** (vs 1 letzte HB → NEUE BTC BUY @ 01:34 UTC):
  1. **BTCUSD BUY** @ $64,437.10 → $64,567.15
     - PnL: **+$0.18 (+0.28%)** ✅ (frisch, 22 min alt)
     - Size: 0.002 BTC (~$129 nominal) — Mini-Position
  2. **ETHUSD BUY** @ $1,711.11 → $1,742.395
     - PnL: **+$2.02 (+3.11%)** ✅ (vs +$2.57, leichter Retrace)
     - Size: 0.076 ETH (~$132 nominal)
     - Age: ~206 min
- **Net unrealized: +$2.20**
- 1d closed: 1 trade (BTC SELL -$0.96 @ 01:23 UTC, unverändert)
- All-time: **1238 trades**, WR **39.8%**, PF **0.79**, totalProfit **-$557.26**

## Delta vs #3084 (vor 30 min)

- **NEUE Position:** BTC BUY @ $64,437.10 (Bot hat reagiert)
- ETH BUY: +$2.57 → +$2.02 (-$0.55 retrace)
- Net: +$2.57 → +$2.20
- Balance: $868.00 → $867.52 (-$0.48)

## SSH-ESCALATION (10/11 FIRED) — unverändert

- DD-Trigger mehrfach ÜBERSCHRITTEN, Equity-Trigger $980 erfüllt
- Auto-Stop Mechanismus existiert nicht → OBSERVE-MODE
- Realität: 2 Mini-Pos, Net +$2.20, KEIN Live-Risk

## Marvin Status

- 03:56 Berlin Mo früh — schläft tief
- **KEIN Notify** — alles winzig
- OBSERVE-MODE

## Decision

- **HEARTBEAT_OK** ✅
- Stille HB — Nächste in ~30min
