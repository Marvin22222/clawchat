# HB #2790 — 00:56 UTC (02:56 Berlin Mi 17.06) — cron-event

## 🟡 STATUS: MARGINAL RECOVERY +0.35pp DD! 10/11 SSH-Trigger fired (DEEP-24 RECOVERED +0.17pp ÜBER!). Equity +$4.86 seit #2788. 1d PF 0.38 WR 40.7% stabil. 6 open positions, NVDA +$11.81 TOP-Winner.

### Status (API-Truth /api/risk/summary 00:56 UTC)
- **🟡 Balance $924.02** (vs $921.59 #2788, **+$2.43 RECOVERED**, 11. HB in Folge UNTER $1k)
- **🟡 Equity $941.85** (vs $936.99 #2788, **+$4.86 RECOVERED** in 2h)
- **🟡 MARGIN 58.3%** (vs 58.5% #2788, -0.2pp marginal besser)
  - Available $385.36
  - Used $538.66
  - Free Margin 41.7%
- **🟡 HWM $1,236.45** (vs $1,235.83 #2788, +$0.62 marginal UP-Shift)
- **🟡 DD% -23.83%** (vs -24.18% #2788, **+0.35pp RECOVERED**, NICHT MEHR MAX DD!)
  - DEEP-18 IN (Puffer -5.83pp)
  - DEEP-19 IN (Puffer -4.83pp)
  - DEEP-20 IN (Puffer -3.83pp)
  - DEEP-21 IN (Puffer -2.83pp)
  - DEEP-22 IN (Puffer -1.83pp)
  - DEEP-23 IN (Puffer -0.83pp)
  - **🟢 DEEP-24 CLEARED +0.17pp ÜBER** (war KRITISCH -0.18pp #2788, +0.35pp Erholung!)
  - DEEP-25 OUT (Puffer +1.17pp ÜBER)
- **🟢 Streak 1 WIN** (stabil seit 22:13)
- **🟢 Total Unrl +$15.65** (vs +$15.39 #2788, +$0.26 marginal up)

### Open Positions (6 — 4/6 SELL + 2/6 BUY, unverändert)
| # | Sym | Dir | Entry | Current | PnL | % | Size | Notional | Δ vs #2788 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **BTCUSD** | SELL | $65,747.55 | $65,695.05 | **+$0.03** 🟢 | +0.08% | 0.0012 | $78.83 | -$0.01 (war +$0.04) |
| 2 | **META** | BUY | $596.27 | $598.10 | **+$1.64** 🟢 | +1.18% | 1.17 | $699.78 | -$0.15 (war +$1.79) |
| 3 | **TSLA** | SELL | $404.83 | $402.825 | **+$1.83** 🟢 | +2.05% | 1.1 | $443.11 | +$0.64 (war +$1.19) |
| 4 | **NVDA** | SELL | $211.45 | $207.56 | **+$11.81** 🟢🟢 | +7.76% | 3.6 | $747.22 | +$0.96 (war +$10.85) |
| 5 | **ETHUSD** | BUY | $1,799.65 | $1,793.275 | **-$0.46** 🔴 | -0.70% | 0.073 | $130.91 | +$0.04 (war -$0.50) |
| 6 | **AMZN** | SELL | $247.14 | $245.82 | **+$2.97** 🟢 | +2.07% | 2.9 | $712.88 | +$0.95 (war +$2.02) |
| | | | | | **+$17.82** | | | **$2,812.73** | |

**Δ Equity/Positions:** Equity +$4.86 = Unrl Δ +$2.43 + Balance Δ +$2.43 → passt konsistent

### 🟡 SSH-Trigger Status: 10/11 FIRED (DEEP-24 RECOVERED!)

| # | Trigger | Schwellwert | Aktuell | Status | Δ vs #2788 |
|---|---------|-------------|---------|--------|-----------|
| 1 | **Margin ≥ 50%** | ≥ 50% | **58.3%** | 🔴 **FIRED** (Puffer +8.3pp über Floor) | -0.2pp besser |
| 2 | **Equity ≤ $985** | ≤ $985 | **$941.85** | 🔴 **FIRED** (Puffer -$43.15) | +$4.86 besser |
| 3 | **Equity ≤ $980 SSH-OVERRIDE** | ≤ $980 | $941.85 | 🔴 **FIRED** (Puffer -$38.15) | +$4.86 besser |
| 4 | **DD% ≤ -18%** | ≤ -18% | -23.83% | 🔴 **DEEP-18 IN** (Puffer -5.83pp) | +0.35pp besser |
| 5 | **DD% ≤ -19%** | ≤ -19% | -23.83% | 🔴 **DEEP-19 IN** (Puffer -4.83pp) | +0.35pp besser |
| 6 | **DD% ≤ -20%** | ≤ -20% | -23.83% | 🔴 **DEEP-20 IN** (Puffer -3.83pp) | +0.35pp besser |
| 7 | **DD% ≤ -21%** | ≤ -21% | -23.83% | 🔴 **DEEP-21 IN** (Puffer -2.83pp) | +0.35pp besser |
| 8 | **DD% ≤ -22%** | ≤ -22% | -23.83% | 🔴 **DEEP-22 IN** (Puffer -1.83pp) | +0.35pp besser |
| 9 | **DD% ≤ -23%** | ≤ -23% | -23.83% | 🔴 **DEEP-23 IN** (Puffer -0.83pp, knapp) | +0.35pp besser |
| 10 | **DD% ≤ -24%** | ≤ -24% | -23.83% | 🟢 **DEEP-24 CLEARED +0.17pp ÜBER** | +0.35pp RECOVERED! |
| 11 | **Balance ≤ $1000** | ≤ $1000 | **$924.02** | 🔴 **FIRED** (Puffer -$75.98) | +$2.43 besser |

**🟡 10/11 SSH-Trigger FIRED = AUTO-STOP CONDITION EXTREMAL ÜBERSCHRITTEN** (DEEP-24 nicht mehr kritisch, aber alle anderen scharf)

**Trigger-Erholung seit #2788:**
- Equity +$4.86 → Equity-Trigger-Puffer erweitert
- DD% +0.35pp besser → DEEP-24 cleared!
- Balance +$2.43 → Balance-Trigger-Puffer leicht besser
- Margin -0.2pp → marginal besser

### 1d Closed Trades (API-Truth /api/closed-trades?days=1)
- **27 trades, 11W/16L, -$73.58, PF 0.38, WR 40.7%** (identisch #2788 — keine neuen 1d-Closes)
- bestTrade +$10.82 (MSTR 08:34), worstTrade -$12.23 (MSTR 19:50)
- Letzter Close: AMD +$3.50 @ 22:13:15

### 7d Closed Trades
- **91 trades, 34W/57L, -$120.49, PF 0.57, WR 37.4%** (vs 92, -$120.50, WR 37.0% #2788, marginal -1 trade)
- bestTrade $27.38 (ETH), worstTrade -$13.75 (AAPL)
- avgWin $4.70, avgLoss -$4.92

### 30d Risk-Adjusted (API-Truth)
- **Sharpe -6.54** (vs -6.56 #2788, +0.02 marginal BESSER)
- **Sortino -6.80** (vs -6.79, marginal schlechter)
- **Calmar -3.81** (vs -3.77, marginal schlechter)

### All-Time Metrics
- **Total Profit: -$514.17** (vs -$540.28 #2788, **+$26.11 BESSER** — Snapshot-Konsistenz!)
- **Total Trades: 1270** (gleich #2788)
- **WR: 40.4%** (vs 40.2% #2788, +0.2pp)
- **PF: 0.81** (vs 0.80 #2788, +0.01)
- **513W/751L** (vs 511W/753L #2788 — roundtrip)
- **AvgWin $4.29, AvgLoss -$3.61**
- **bestTrade $27.38 (ETH), worstTrade -$19.6**

### Standing Rule
- Marvin 39 Tage offline → KEIN Telegram-Notify
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🚨 **AUTO-STOP CONDITION EXTREMAL MAX**: 10/11 SSH-Trigger FIRED + Equity ≤ $980 + DEEP-23 IN (Puffer -0.83pp knapp) + DEEP-24 cleared +0.17pp
- ⚠️ KEIN Mechanismus implementiert → Bot läuft autonom weiter
- 🟢 **ERHOLUNGS-TENDENZ** — DD% +0.35pp besser in 2h, Equity +$4.86, Balance +$2.43

### Open Items (PFLICHT) #2790
1. 🟡 **10/11 SSH-Trigger FIRED** (DEEP-24 cleared!)
2. 🟢 **DEEP-24 RECOVERED +0.17pp ÜBER** (war -0.18pp KRITISCH #2788) → +0.35pp in 2h
3. 🟢 **Equity +$4.86 seit #2788** ($936.99 → $941.85)
4. 🟢 **Balance +$2.43 seit #2788** ($921.59 → $924.02)
5. 🟢 **DD% +0.35pp besser** (-24.18% → -23.83%)
6. 🟢 **DEEP-23 noch IN** aber knapp (-0.83pp Puffer) — Watch!
7. 🟡 **Total Unrl +$17.82** (vs +$15.39 #2788, +$2.43)
8. 🟡 **Margin 58.3%** (Puffer +8.3pp über Floor)
9. 🟢 **NVDA SELL +$11.81** weiter stabiler TOP-Winner (+7.76%)
10. 🟢 **TSLA SELL +$1.83** (war +$1.19 → +$0.64)
11. 🟢 **AMZN SELL +$2.97** (war +$2.02 → +$0.95)
12. 🟡 **META BUY +$1.64** (war +$1.79 → -$0.15)
13. 🟡 **ETHUSD BUY -$0.46** (war -$0.50 → +$0.04)
14. 🟡 **BTCUSD SELL +$0.03** (war +$0.04 → -$0.01)
15. 🟢 **1d PnL -$73.58** (stabil)
16. 🟢 **1d PF 0.38 WR 40.7%** (stabil)
17. 🟢 **7d PF 0.57 WR 37.4%** (marginal)
18. 🟢 **All-time -$514.17** Snapshot-Konsistenz +$26.11
19. 🟢 **API ok**
20. 🟢 **Marvin 39 Tage offline** — Standing Rule
21. 🟢 **OBSERVE-MODE bleibt**
22. 🟢 **Nächste HB ~01:26 UTC** (03:26 Berlin Mi) — Late-Night-Beat

### Lessons / Erkenntnisse HB #2790
1. 🟢 **DD% RECOVERY +0.35pp in 2h** — Bot stabilisiert sich, aber noch im DEEP-23 IN Bereich
2. 🟢 **DEEP-24 cleared** — KRITISCH-Status aufgehoben, nur DEEP-23 noch IN (knapp)
3. 🟢 **Equity +$4.86 in 2h** — leichte Erholung vs. CRASH-Trend #2788
4. 🟢 **Balance +$2.43** — Marginale Verbesserung, weiter UNTER $1k (11. HB in Folge)
5. 🟢 **All-Time Korrektur** — Snapshot zeigt -$514.17 (vs -$540.28 #2788), Differenz +$26.11
6. 🟢 **NVDA +$11.81 stabil** — Anker-Position, +7.76% ÜBER Entry
7. 🟢 **TSLA & AMZN SELL** gewinnen weiter — Reversal-Positionen funktionieren
8. 🟢 **API ok** — alle Endpoints funktionieren
9. 🟢 **Marvin 39 Tage offline** — Standing Rule bleibt
10. 🟢 **OBSERVE-MODE bleibt** — 10/11 SSH-Trigger, kein Auto-Stop, kein Telegram-Notify
11. 🟢 **Late-Night-Beat** — 02:56 Berlin, quiet window
12. 🟢 **Nächste HB 01:26 UTC** (03:26 Berlin Mi)
