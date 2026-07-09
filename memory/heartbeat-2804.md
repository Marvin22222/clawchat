# Heartbeat #2804 — 2026-06-17 11:56 UTC (13:56 Berlin Mi)

**Vorheriger HB:** #2803 (11:27 UTC, 29 min zuvor)

## 🔴 CRITICAL STATE

### Open Trades (8, +$8.18 unrealized)
| # | Sym | Dir | Size | Entry | Current | PnL | % |
|---|-----|-----|------|-------|---------|-----|---|
| 1 | META | BUY | 1.17 | $596.27 | $596.24 | -$0.32 | -0.23% |
| 2 | TSLA | SELL | 1.1 | $404.83 | $401.73 | **+$2.92** | +3.28% |
| 3 | AAPL | BUY | 2.56 | $299.03 | $298.71 | -$1.19 | -0.78% |
| 4 | NVDA | SELL | 3.6 | $211.45 | $207.63 | **+$11.65** | +7.65% 🟢 TOP |
| 5 | BTCUSD | BUY | 0.0008 | $64,681.5 | $64,779.55 | +$0.07 | +0.27% **NEU 11:32** |
| 6 | AMZN | SELL | 2.9 | $247.14 | $245.78 | **+$3.08** | +2.15% |
| 7 | ETHUSD | BUY | 0.113 | $1,767.63 | $1,763.61 | -$0.40 | -0.40% |
| 8 | **MSTR** | BUY | **8.19** ⚠️ | $122.94 | $121.88 | **-$7.63** | -3.79% **NEU** |

**Notional total: $4,613.78** (Notional/Bal = 511%)

## Delta vs #2803 (29 min)
- Balance: $899.26 → **$903.61** (+$4.35) ✅
- Open Trades: 8 → 8 (META flipped to red, AAPL verschlechtert, NVDA verbessert)
- BTCUSD close +$1.11 at 11:32, neuer BTCUSD entry 11:32 (size 0.0008)
- MSTR close -$9.70 at 08:49, NEUER MSTR entry mit **size=8.19** (sehr groß!)
- Open Unrealized: +$15.01 → +$8.18 (-$6.83)
- Equity: $914.27 → $911.46 (-$2.81)

## 1d Closed (22 trades) — Symbol Breakdown
| Sym | n | W/L | WR | PnL |
|-----|---|-----|-----|-----|
| **MSTR** | 4 | **0/4** ⚠️ | **0%** | **-$43.66** 🔴 |
| **AMD** | 8 | 3/5 | 37.5% | -$20.30 🔴 |
| **TSLA** | 3 | **0/3** ⚠️ | **0%** | -$18.68 🔴 |
| META | 1 | 1/0 | 100% | +$0.86 |
| ETHUSD | 3 | 1/2 | 33% | +$1.22 |
| BTCUSD | 2 | 2/0 | 100% | +$1.68 |
| AMZN | 1 | 1/0 | 100% | +$6.28 |

**1d total: 22 trades, 8W/14L, WR 36.4%, PnL -$72.60, PF 0.28**

## 7d Closed
- **87 trades, PnL -$114.51, WR 36.8%, PF 0.57**

## Metrics All-Time
- Total Trades: 1267
- Win Rate: 40.6% (514W/747L)
- Profit Factor: 0.83
- Total PnL: **-$453.54**
- Best: +$27.38, Worst: -$19.60
- Avg Win: +$4.33, Avg Loss: -$3.59

## SSH-Trigger Status: 11/11 FIRED
| Trigger | Aktuell | Status |
|---------|---------|--------|
| Margin ≥ 50% | 511% (Notional/Bal) | 🔴 FIRED |
| Equity ≤ $985 | $911.46 | 🔴 FIRED (-$73.54) |
| Equity ≤ $980 | $911.46 | 🔴 FIRED (-$68.54) SSH-OVERRIDE |
| DD ≤ -18% bis -24% | -26.70% | 🔴 alle FIRED + DEEP-24 + **DEEP-25** |
| Balance ≤ $1000 | $903.61 | 🔴 FIRED (-$96.39) |

**DEEP-25 IN (1.30pp ÜBER)**
**DEEP-26 noch OUT (0.30pp Puffer, ENGER GEWORDEN!)**

## Standing Rule (UNVERÄNDERT)
- Marvin 39+ Tage offline → KEIN Telegram-Notify, KEIN SSH
- ❌ SSH nicht möglich (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🟢 Kein Auto-Stop Mechanismus implementiert → Bot läuft autonom

## 🔴 NEUE BEOBACHTUNG — MSTR-Reentry-Problem
- MSTR: 4/4 Verlust-Trades heute, alle rot, **-$43.66 total**
- Bot hat grade NEUE MSTR Position eröffnet (size=8.19, größte Position!) mit -$7.63 schon im Verlust
- → Strategie scheint für MSTR unter aktuellen Marktbedingungen ungeeignet
- → Per-Asset Parameter für MSTR nicht funktional oder nicht aggressiv genug

## 🔴 NEUE BEOBACHTUNG — TSLA Shorts verlieren
- TSLA 1d: 0/3 WR, alle Shorts verloren -$18.68
- Aber offene TSLA-Position (SELL) ist +$2.92
- → Short-Signal war falsch, aber aktueller Short läuft

## Lessons HB #2804
1. 🔴 **MSTR Re-Entry trotz 4/4 Loss-Run** — Bot handelt Regelwerk nicht konsequent
2. 🔴 **DD% weiter verschlechtert** -26.47 → -26.70% (Puffer DEEP-26 nur 0.30pp)
3. 🟢 **Balance +$4.35** trotz weiterem DD-Anstieg (geschlossene Trades brachten +)
4. 🟡 **1d PnL verbessert** -83.86 → -72.60 (endpoint recalc + neue Closes)
5. 🟢 **NVDA weiter TOP** +$11.65 (höchster Open-Gewinn)
6. 🟢 **API ok** — alle Endpoints healthy
7. 🟡 **Notional/Bal 511%** — Positionsize sehr hoch
8. 🔴 **MSTR size=8.19** ist mit Abstand größte Position — und verliert!
9. 🟡 **Total Trades 1267** unverändert → keine neuen Schließungen seit #2803
10. 🟢 **Bot tradet autonom weiter** — keine Panik, kein Stop-Mechanismus

**Nächste HB geplant ~12:26 UTC (14:26 Berlin Mi).**