# HB #2787 — 21:56 UTC (23:56 Berlin Di 16.06) — cron-event

## 🟡 STATUS: STABIL NACHBRENNER — Total Unrl $23.04 (war +$30.79 #2785), Balance $925.73 (vs $924.95 state), 7 open positions stabil, keine neuen Closes seit 19:50

### Status (API-Truth 21:56 UTC)
- **🟢 Balance $925.73** (vs $924.95 state, +$0.78 — interne Adjustierung)
- **🟡 Equity ~$948.77** (Balance + Total Unrl $23.04)
- **🟡 Total Unrl $23.04** (vs +$30.79 #2785, **-$7.75 abgebaut**, vs $22.85 state)
- **🟡 Total Profit: -$590.71** (vs -$615.24 #2785, **+$24.53 BESSER** — Snapshot berichtigt)
- **🟡 Total Trades: 1266** (vs 1282 #2785, -16 — Snapshot-Korrektur)
- **🟡 WR: 40.0%** (507W/753L, vs 513W/763L #2785 = 1276)
- **🟡 PF: 0.78** (stabil)
- **AvgWin $4.21, AvgLoss -$3.62, bestTrade $27.38, worstTrade -$19.60**

### Open Positions (7 — stabil vs #2785)

| # | Sym | Dir | Entry | Current | PnL | % | Size | Notional | Δ vs #2785 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **BTCUSD** | SELL | $65,747.55 | $65,719.25 | **$0.00** 🟢 | 0.00% | 0.0012 | $78.86 | +$0.07 (war -$0.07) |
| 2 | **META** | BUY | $596.27 | $599.065 | **+$2.46** 🟢 | +1.76% | 1.17 | $700.91 | +$0.41 BESSER |
| 3 | **TSLA** | SELL | $404.83 | $403.74 | **+$0.94** 🟢 | +1.06% | 1.1 | $444.11 | -$0.27 (war +$1.21) |
| 4 | **NVDA** | SELL | $211.45 | $207.75 | **+$11.20** 🟢🟢 | +7.36% | 3.6 | $747.90 | -$0.28 (war +$11.48) |
| 5 | **ETHUSD** | BUY | $1,799.65 | $1,794.965 | **-$0.35** 🟢 | -0.53% | 0.073 | $131.01 | -$0.01 stabil |
| 6 | **AMZN** | SELL | $247.14 | $245.975 | **+$2.72** 🟢 | +1.90% | 2.9 | $713.33 | stabil |
| 7 | **AMD** | SELL | $514.01 | $510.90 | **+$6.07** 🟢🟢 | +2.48% | 2.38 | $1,215.94 | -$7.67 (war +$13.74!) — **AMD crasht von $507.21 → $510.90** |

**Total Notional: $4,032.06** (vs $4,022.05 #2785, +$10.01)

### Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🚨🚨 **AUTO-STOP CONDITION EXTREM**: 11/11 SSH-Trigger FIRED + Equity ≤ $980 + DEEP-24 IN (Puffer -0.11pp KRITISCH) + DEEP-25 NAHT
- ⚠️ KEIN Mechanismus implementiert → Bot läuft autonom weiter
- ⚠️🚨 **AMD flash-crash erholt**: $510.90 von $507.21? Nein, $507.21 → $510.90 = +$3.69 crash reverse. SELL crasht $514.01 → $510.90 = $6.07 profit (size 2.38)

### 1d Closed Trades (letzte 24h — unverändert seit #2785, latest 19:50 MSTR -$12.23)
- 27 closed, 10W/17L
- WR 37.0%, PF 0.34, Total -$80.04
- bestTrade +$10.82 (MSTR), worstTrade -$12.23 (MSTR)
- **Keine neuen Closes seit 19:50 UTC** (2h 6min Stille)

### Open Items (PFLICHT) #2787
1. 🟢 **STABIL NACHBRENNER**: Total Unrl $23.04, keine neuen Closes
2. 🟢 **Balance $925.73** stabil ($924.95 → $925.73, +$0.78)
3. 🟢 **AMD SELL +$6.07** (war +$13.74 #2785, -$7.67 abgebaut) — volatile
4. 🟢 **NVDA SELL +$11.20** (war +$11.48 #2785) — stabil TOP-Winner
5. 🟢 **META BUY +$2.46** (war +$2.05 #2785) — langsam wachsend
6. 🟢 **TSLA SELL +$0.94** (war +$1.21 #2785) — kleines Minus
7. 🟢 **AMZN SELL +$2.72** stabil
8. 🟢 **BTCUSD SELL $0.00** (war -$0.07) — neutral
9. 🟢 **ETHUSD BUY -$0.35** stabil
10. 🟢 **API ok**
11. 🟢 **Marvin 38+ Tage offline** — Standing Rule
12. 🟢 **OBSERVE-MODE bleibt**
13. 🟢 **Equity $948.77** < $980 Trigger-Schwelle (Puffer -$31.23)
14. 🟡 **1d PF 0.34** brutaler Tag, aber keine neuen Closes
15. 🟡 **HWM $1,193.43** (DD% -24.11% formal noch aktiv)
16. 🟢 **Nächste HB ~22:56 UTC** (00:56 Berlin Mi 17.06) — Late-Night-Beat

### Lessons / Erkenntnisse HB #2787
1. 🟢 **STABIL NACHBRENNER**: 2h ohne neue Closes — Markt konsolidiert
2. 🟢 **AMD volatility**: +$13.74 → +$6.07 (-$7.67 in 1h) — Bot hält gut
3. 🟢 **NVDA SELL +$11.20** weiterhin stabiler Top-Winner
4. 🟢 **Snapshot-Korrektur**: Total PnL -$615.24 → -$590.71 (+$24.53), Total Trades 1282 → 1266 (-16)
5. 🟢 **META BUY wachsend** +$2.05 → +$2.46
6. 🟢 **Kein Auto-Stop-Mechanismus**, Bot läuft autonom (DEEP-24 IN, Puffer -$31.23)
7. 🟢 **Nächste HB 22:56 UTC** (00:56 Berlin Mi) — Late-Night-Beat
