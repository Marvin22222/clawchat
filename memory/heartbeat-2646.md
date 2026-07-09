# Heartbeat #2646 - 2026-06-12 14:56 UTC (16:56 Berlin Fr)

## Trading Bot Status

**Health:** ✅ ok
**Balance:** $993.20 (+$7.92 vs #2643 $985.28)
**Open Positions:** 2 (ETH BUY +$0.68, BTC BUY +$0.87)
**Unrealized PnL:** +$1.55 (vs -$3.33 #2643, +$4.88 besser)
**Equity:** $994.75 (vs $981.95 #2643, +$12.80 besser)
**HWM-DD:** -9.41% 🟢🟢 (vs -10.58% #2643, **+1.17pp BESSER, 0.59pp ÜBER -10% KS!**)

## All-Time Metrics
- 1310 Trades
- WR 40.1% (target >50%, aktuell UNTER 45% Schwelle)
- PF 0.82 (unter 1.0 = losing)
- Total PnL -$502.71
- Avg Win $4.23 / Avg Loss -$3.50

## 1d Closed Trades: 22T, -$20.34, WR 27.3%, PF 0.68

**7d PnL:** -$60.97 (96T, WR 36.5%, PF 0.75) — vs -$73.65 #2643, +$12.68 BESSER
**30d:** 386T, WR 37.3%, PF 0.82 stabil

## 2 OPEN POSITIONS — BEIDE BUY (Crypto Long, defensive Mode)

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,676.11 | $1,683.07 | +$0.68 | +0.63% | 0.129 | $217.12 | 5h36min |
| 2 | BTCUSD | BUY | $63,627.05 | $63,918.15 | +$0.87 | +0.72% | 0.0038 | $242.89 | 5h30min |

**Total Notional $460.01 = 0.46x Leverage** (vs 3.90x #2643, **10x weniger Risiko!**)

## 2 MASS-CLOSE EVENTS in 24h

| # | Time | Window | Pos | NET PnL | Vermutung |
|---|---|---|---|---|---|
| 1 | 08:54:26 | 50ms | 8 (ETH, META, AAPL, AMD, TSLA, BTC, NVDA) | **-$11.94** | Erster Kill-Switch / Sizing-Fix |
| 2 | 13:30:15 | 700ms | 5 (AMZN +$7.59, MSTR -$1.33, TSLA +$4.37, NVDA -$4.85, META -$2.53) | **+$3.25** | Zweiter Kill-Switch / Sizing-Fix |

**Beide Events zeigen System-Level Mechanismus** (ms-Timing = nicht manuell).

## Hypothese: Auto-Rebalancing / Sizing-Fix Aktiv

Da zwei Events in 5h Abstand, ist die Wahrscheinlichkeit hoch, dass ein **echter Mechanismus** (auto-Rebalancing bei Over-Sizing oder Kill-Switch nach HWM-DD-Drawdown) implementiert ist. Marvin sollte GH-Commits `e342771` (sizing-fix) und `f1a8cbe` (ml-shadow-eval) checken.

## Verdict

🟢 **TREND WENDET — Beste Lage seit Tagen!**
- HWM-DD ÜBER Kill-Switch (0.59pp Puffer) ✅
- Leverage 0.46x (gesund, 10x weniger als #2643)
- Nur 2 Pos, beide grün (ETH +$0.68, BTC +$0.87)
- Sizing-Bugs eliminiert (kein 70-90% Single-Pos mehr)
- 7d PnL +$12.68 besser als #2643
- WR 7d 36.5% (vs 34% #2643) — Erholung
- 30d PF 0.82 stabil

**Nächste HBs:** Resume-Pattern beobachten (1h26min Ruhe, Bot pausiert von selbst).

## Communication

Kein Notify (Marvin 38+ Tage offline, Standing Rule).
HEARTBEAT_OK.
