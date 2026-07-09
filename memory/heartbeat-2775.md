# Heartbeat #2775 — 2026-06-16 11:26 UTC / 13:26 Berlin Di 16.06

**Status:** 🟡 **RECOVERY stabil** — Equity $992.02 ÜBER $980 SSH-OVERRIDE, 3/7 SSH-Trigger (unverändert)

## Key Metrics (vs #2774 10:56 UTC)
- **Balance:** $985.56 (+$1.05) — stabil um $985
- **Equity:** $992.02 (+$2.31) — über $980 SSH-Floor
- **Open Pos:** 8 (stabil, BTCUSD + MSTR FLIPs)
- **Total Unrl:** +$6.46 (+$1.26)
- **HWM:** $1,218.60 (stabil, kein neuer Peak)
- **DD%:** **-18.59%** (+0.16pp BESSER, **RAUS aus DEEP-20 Puffer**, weg von -19%)
- **Streak:** weiter 2 WIN (kein neuer Close im 30min-Fenster)

## 8 Open Positions
| # | Symbol | Dir | Entry | Current | PnL | % | Δ vs #2774 |
|---|--------|-----|-------|---------|-----|---|------------|
| 1 | AMD | BUY | 545.04 | 551.695 | **+$8.27** 🟢 TOP | +4.99% | +$3.02 (AMD stieg weiter) |
| 2 | AMZN | BUY | 242.99 | 247.31 | **+$6.53** 🟢 | +7.46% | -$1.22 (marginal) |
| 3 | TSLA | BUY | 404.66 | 408.07 | **+$5.99** 🟢 | +3.52% | NEU seit #2774 (09:45 entry) |
| 4 | ETHUSD | BUY | 1780.4 | 1790.185 | **+$0.80** 🟢 | +0.86% | -$0.46 (ETH leicht abgegeben) |
| 5 | BTCUSD | **SELL** | 66544.85 | 66369.75 | **+$0.19** 🟢 | +0.38% | **🔄 FLIP** (10:39, BUY→SELL, BTC fiel) |
| 6 | NVDA | SELL | 211.45 | 212.215 | **-$2.64** 🔴 | -1.73% | -$2.17 (NVDA stieg, SELL verliert) |
| 7 | META | BUY | 595.93 | 591.32 | **-$5.79** 🔴 | -3.60% | -$1.40 (META fällt weiter) |
| 8 | MSTR | **BUY** | 132.74 | 131.62 | **-$6.89** 🔴 BOTTOM | -4.38% | **🔄 FLIP** SELL 134.38→BUY 132.74 |

5 winning / 3 losing — Live WR 62.5% (stabil)

## 🔴 SSH-Trigger 3/7 (UNVERÄNDERT vs #2774)
- ✅ Margin ~80% > 50% → FIRED
- ✅ DD-18 -18.59% < -18% → FIRED
- 🟢 DD-19 -18.59% > -19% → CLEARED (+0.41pp Puffer, **RAUS aus DEEP-20!**)
- 🟢 DD-20 → CLEARED
- 🟢 DD-21 → CLEARED
- 🔴 Balance $985.56 < $1000 → FIRED (Puffer -$14.44)
- 🟢 Equity $992.02 > $985 → CLEARED (Puffer +$7.02)

## 24h Metrics (18 Closes, days=1)
- **WR 44.4%** (8W/10L, stabil)
- **Total PnL -$0.86** (nahe Break-Even)
- **Avg Win $6.30 / Avg Loss -$5.12** (PF ~0.98)
- bestTrade +$27.38 (ETHUSD), worstTrade -$10.71

## All-time (DB-Recalc, /api/metrics)
- TotalProfit **-$514.90**, 1267 trades
- WR 39.9%, PF 0.80
- AvgWin $4.18 / AvgLoss -$3.47
- bestTrade +$27.38, worstTrade -$19.60

## Delta vs #2774 (30min)
- Balance: +$1.05
- Equity: +$2.31
- Unrealized: +$1.26
- DD%: +0.16pp BESSER
- 24h WR: stabil 44.4%

## Lessons
1. 🟢 **DD% verbessert** -18.75% → -18.59% (+0.16pp), **RAUS aus DEEP-20 Puffer**
2. 🟢 **Equity $992.02 ÜBER $980 SSH-Floor** (Puffer +$12.02)
3. 🟡 **SSH-Trigger 3/7 stabil** (Margin 80%, DD-18, Balance<$1k)
4. 🟡 **BTCUSD FLIP** BUY→SELL 10:39 (BTC fiel 66544→66369) — SELL profitiert
5. 🟡 **MSTR FLIP** SELL 134.38→BUY 132.74 — neuer Trade, sofort -$6.89
6. 🟡 **NVDA SELL verliert** -$2.64 (-1.73%) — NVDA stieg auf 212.21
7. 🟡 **AMD TOP** +$8.27 (+4.99%) — stärkster Winner
8. 🟡 **TSLA stabil** +$5.99 nach 1.5h
9. 🟡 **MSTR BOTTOM** -$6.89 nach nur 2h (schneller Re-Entry flop)
10. 🟡 **Kein Close im 30min-Fenster** — alle 8 Pos offen
11. 🟡 **All-time totalProfit korrekt** -$514.90 (state.json hatte veraltete -$1471.03)

## Action
- **No Telegram-Notify** (Marvin 38+ Tage offline, Standing Rule)
- **No SSH-Action** (Marvin offline, kein Operator)
- **OBSERVE & LOG** — Recovery stabil, DD% leicht verbessert
- Nächste HB ~11:56 UTC (13:56 Berlin Di)
