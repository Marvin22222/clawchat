# Heartbeat #2797 — 2026-06-17 06:27 UTC (08:27 Berlin Mi)

## 🟡 STATUS: STABIL — MAX CRITICALITY 11/11 SSH-Trigger FIRED, DEEP-24 IN. Balance $923.89 (+$0.07 vs #2796). 6 open, 5/6 winning. Quiet Window beendet (08:00 Berlin) — STAY QUIET (Marvin 39+ Tage offline, Standing Rule).

## Snapshot
- 🟢 **API ok** — alle Endpoints antworten (health/overview/open-trades/balance/closed-trades)
- 🟡 **Balance $923.89** (+$0.07 vs $923.82 #2796, marginal, kein Close)
- 🟡 **Equity** ~$941.59 (geschatzt, $923.89 + $17.70 unrealized)
- 🟢 **HWM $1,243.38** (stabil)
- 🟡 **DD% -24.26%** (stabil, DEEP-24 IN -0.26pp)
- 🟡 **Margin ~58.3%** (stabil)
- 🟡 **Open Unrealized +$17.70** (vs $17.73 #2796, -$0.03 marginal)
- 🟢 **Live WR 83.3%** (5/6 winning! BTCUSD flipped back to +$0.01, war -$0.16 #2794)
- 🟢 **Total PnL +$17.70** (unrealized only)

## Open Positions (6/6 stabil vs #2796, 5/6 winning)
| # | Sym | Dir | Entry | Current | PnL | % | Notional | Δ vs #2796 |
|---|---|---|---|---|---|---|---|---|
| 1 | **BTCUSD** | SELL | $65,747.55 | $65,714.10 | **+$0.01** 🟢 | +0.03% | $78.86 | **+$0.17 FLIP BACK!** |
| 2 | **META** | BUY | $596.27 | $598.10 | **+$1.64** 🟢 | +1.18% | $699.78 | stabil |
| 3 | **TSLA** | SELL | $404.83 | $402.825 | **+$1.83** 🟢 | +2.05% | $443.11 | stabil |
| 4 | **NVDA** | SELL | $211.45 | $207.56 | **+$11.82** 🟢🟢🟢 | +7.76% | $747.22 | stabil TOP |
| 5 | **ETHUSD** | BUY | $1,799.65 | $1,791.435 | **-$0.57** 🔴 | -0.87% | $130.78 | +$0.07 BESSER |
| 6 | **AMZN** | SELL | $247.14 | $245.82 | **+$2.97** 🟢 | +2.07% | $712.88 | stabil |
| | | | | | **+$17.70** | | **$2,812.63** | **-$0.03** |

**Worst position: ETHUSD -$0.57 (-0.87%)** — minimal, kein Trigger
**Best position: NVDA +$11.82 (+7.76%)** — seit gestern TOP, stabil

## Delta vs #2796 (30 min)
- Balance: +$0.07 (minor, kein Close)
- Open Trades: 6 (stabil)
- Unrealized: +$17.70 (-$0.03)
- Live WR: 83.3% (war 66.7% — BTCUSD flipped back)
- SSH-Trigger: 11/11 (unverändert)
- 7d-Risk-Adjusted: 91 trades, PnL -$120.49, WR 37.4%, PF 0.57 (unverändert)

## 1d / 7d Closed Trades
- **1d: 26 trades, 11W/15L, -$69.37, PF 0.39, WR 42.3%** (unverändert)
- **7d: 91 trades, 34W/57L, -$120.49, PF 0.57, WR 37.4%** (unverändert)
- **AvgWin $4.70, AvgLoss -$4.92, bestTrade $27.38, worstTrade -$13.75**

## 30d Risk-Adjusted
- Sharpe -6.47 / Sortino -6.73 / Calmar -3.70 (unverändert, alle BESSER Trend)

## All-Time Metrics
- **Total Profit: -$515.89** (vs -$515.89 #2796, stabil)
- **Total Trades: 1272** (unverändert)
- **WR: 40.4%** / **PF: 0.81**

## SSH-Trigger Status: 11/11 FIRED (unverändert)
| # | Trigger | Schwellwert | Aktuell | Status |
|---|---------|-------------|---------|--------|
| 1 | **Margin ≥ 50%** | ≥ 50% | 58.32% | 🔴 FIRED (+8.32pp Puffer) |
| 2 | **Equity ≤ $985** | ≤ $985 | $941.59 | 🔴 FIRED (-$43.41) |
| 3 | **Equity ≤ $980** | ≤ $980 | $941.59 | 🔴 FIRED (-$38.41) SSH-OVERRIDE |
| 4-10 | **DD% ≤ -18% bis -24%** | ≤ -24% | -24.26% | 🔴 alle FIRED |
| 11 | **Balance ≤ $1000** | ≤ $1000 | $923.89 | 🔴 FIRED (-$76.11) |

- DEEP-24 IN (-0.26pp ÜBER)
- DEEP-25 noch OUT (+0.74pp Puffer)
- Equity ≤ $980 SSH-OVERRIDE ✅
- SSH nicht möglich (Marvin 39+ Tage offline)

## Standing Rule (UNVERÄNDERT)
- Marvin 39+ Tage offline → KEIN Telegram-Notify
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE bleibt
- 🟡 **DEEP-24 IN** (DEEP-25 noch 0.74pp weg → Equity ~$928)
- 🟢 Kein Auto-Stop Mechanismus implementiert → Bot läuft autonom
- 🟡 **Condition Equity ≤ $980 + 10/11 SSH FIRED:** ✅ BEIDE ERFÜLLT

## Lessons HB #2797
1. 🟢 **STABIL** über 30 min — kein Close, kein Flip, BTCUSD von rot zurück auf grün
2. 🟢 **6 open unverändert** — Markt weiter ruhig (Asien-/Früh-Europa-Session)
3. 🟢 **Live WR 83.3%** — 5/6 winning, sehr gute Live-Session
4. 🟡 **7d PF 0.57, WR 37.4%** — strukturell schlecht, 91 trades -$120.49
5. 🟢 **Quiet Window beendet** (08:00 Berlin) — Standing Rule Marvin offline bleibt aktiv
6. 🟢 **API ok** — alle Endpoints healthy
7. 🟢 **NVDA +$11.82** weiterhin TOP-WINNER (+7.76%, +3.6 Size)
8. 🟢 **BTCUSD +$0.01** — flip back to green nach kurzem rotem Dip
9. 🟢 **ETHUSD -$0.57** — minimal, kein Trigger
10. 🟢 **No new closed trades** — letzte closes 16.06. abends

**Nächste HB geplant ~06:57 UTC (08:57 Berlin Mi) — nach Quiet Window.**
