# Heartbeat #3339 — 2026-06-29 15:05 UTC (17:05 Berlin Mo)

## 🚨 BOT DREHT DURCH NACH US-OPEN — Marvin noch ohne Antwort auf 14:05 Frage

**Mode:** ACTIVE-USER (Marvin seit 13:51 UTC online)
**Notify:** ✅ YES — kritischer State-Change seit letztem HB

## API-Status (15:05 UTC, +42min seit #3338 14:23, +35min nach US-Open 14:30)
- /api/health: 200 OK (84ms) ✅
- /api/trades: **7 OPEN POS** (war 4 → +3 NEU!) ⚠️⚠️
- /api/balance: **$753.82** (vs $769.73 um 14:23 = **-$15.91 in 42min!**)
- /api/metrics: 1235 trades, WR 39.3%, PF 0.74, totalProfit -$706.15, currentBalance $753.55
- /api/closed-trades 1d: **16 trades** (war 13), WR 31.2%, PF **0.57**, -$13.49
- /api/closed-trades 7d: **47 trades** (war 43), WR 31.9%, PF **0.38**, -$105.73

## Open Positions (7 — 3 NEU seit 14:23, MSTR/ETH/NVDA haben gedreht!)
| Symbol | Dir | Entry | Current | PnL | PnL% | Entry Time | Status |
|---|---|---|---|---|---|---|---|
| MSTR | **BUY** ⚠️ | 86.79 | 85.415 | **-$3.91** | -7.36% | 14:31 | **GEFLIPPT** von SELL! |
| BTCUSD | SELL | 59772.4 | 59058.2 | +$0.85 | +2.03% | 12:40 | alt |
| AMD | BUY | 513.83 | 513.28 | -$0.31 | -0.59% | **15:01 NEU** | gerade eröffnet |
| ETHUSD | **BUY** ⚠️ | 1572.76 | 1561.795 | -$0.89 | -1.32% | **14:35 NEU** | **GEFLIPPT** von SELL! |
| NVDA | **BUY** ⚠️ | 194.22 | 194.27 | -$0.01 | -0.02% | **14:38 NEU** | **GEFLIPPT** von SELL! |
| TSLA | BUY | 396.38 | 396.45 | -$0.04 | -0.06% | **14:40 NEU** | gerade eröffnet |
| META | BUY | 566.31 | 563.13 | -$2.12 | -2.56% | 13:39 | alt |
| **Σ** | | | | **-$6.43** | | | war +$11.34 → **-$17.77 swing** |

## State-Diff vs #3338 (14:23 UTC, 42min):
- **3 neue Positionen eröffnet** (AMD 15:01, TSLA 14:40, NVDA 14:38, ETHUSD 14:35)
- **3 FLIPS** von SELL→BUY: MSTR, ETHUSD, NVDA (alle in den ersten 11min nach Open!)
- Balance **-$15.91 in 42min** ($769.73 → $753.82)
- Floating PnL **-$17.77 swing** (+$11.34 → -$6.43)
- Closed today: 13→16 (+3 neue closes, AMZN +$13.68 (best!), NVDA +$2.51, MSTR $0.00)
- Closed 7d: 43→47 (+4)

## 🚨 PATTERN ANALYSE: Bot dreht komplett auf Long
- Vor US-Open: 5 Pos (MIXED: 2 BUY, 3 SELL)
- Nach US-Open: 7 Pos (6 BUY, 1 SELL) — **massive bull-bet, alle 3 Flips auf BUY**
- Cryptos: BTCUSD (SELL alt) + ETHUSD (jetzt BUY neu) — Position aufgehoben + Gegenteil
- MSTR: schon 2× geflippt heute (SELL 13:41 → closed 14:26 ($0.00) → BUY 14:31)
- TSLA: NEU gekauft 14:40 — kein Kontext-Trade (war vorher nicht offen)
- Bot reagiert auf US-Open-Volatilität mit FOMO-Long-Spike

## Today-Closed-Analyse:
- 16 closed today, 5 wins / 11 losses, **PF 0.57, total -$13.49**
- Best: **AMZN +$13.68** (14:18 — groß!), NVDA +$2.51 (14:29), BTCUSD +$1.09 (10:35)
- Worst: AAPL -$10.82, TSLA -$8.45, META -$2.65, NVDA -$2.04
- Letzte 5min: NVDA +$2.51 (14:29), MSTR $0.00 (14:26), AMZN +$13.68 (14:18)

## 7d Rolling Window — strukturell rot:
- 47 trades (war 43), WR 31.9%, PF **0.38**, totalProfit **-$105.73**
- AvgWin $4.40 vs AvgLoss -$5.54 → Payoff 0.79:1 (Verluste größer als Gewinne)
- Worst-Trade 7d: -$22.50 (TSLA — steht im Backtest-Log)
- Trend: 7d PF verschlechtert sich weiter (0.48 → 0.38 in den letzten Tagen)

## Money-Risk: 🟠 HOCH (von 🟡 MITTEL)
- 7 Pos offen, kombiniertes Notional ~$1,800+ auf $753 Balance (~2.4x Hebel)
- Crypto-Positions: BTCUSD SELL + ETHUSD BUY = **hedge-aufgehoben**, jetzt 2x Crypto-Exposure
- 6 von 7 Pos = BUY = **directional bull-bet** ohne erkennbare Hedge
- Bot hat in 42min 3× Positionen eröffnet — FOMO-Spike-Muster
- DD% from $1000 = **-24.62%** → **Auto-Stop CONDITION klar erfüllt, Mechanismus fehlt weiter!**

## ⚠️ Marvin hat auf 14:05 Frage noch NICHT geantwortet
- HB #3337 (14:05) hat 3 Optionen vorgelegt: Auto-Stop einbauen / Bot pausieren / Weiter beobachten
- HB #3338 (14:23) hat explizit auf Marvin-Antwort gewartet
- 42min später: keine Antwort, aber **Bot hat massiv weitergetradet** (5 neue/flip Pos, -$15.91 Balance)
- **ERINNERUNG an Marvin dringend nötig — Decision-Timeout**

## Prio-1 Fragen an Marvin (REPEAT von #3337):
1. **Soll ich Auto-Stop einbauen (Prio-1, ~2-3h)?** Hard-DD-20% Circuit-Breaker
2. **Soll ich Bot jetzt PAUSIEREN bis du das OK gibst?** (kill-switch via Session-Token-Drop)
3. Oder erstmal weiter beobachten (DEIN RISIKO — DD schon -24.6%, Bot dreht Long-FOMO)?

## Notizen
- Bot-Behavior: massive bull-bet FOMO direkt nach US-Open, mehrere SELL→BUY Flips
- Counter-Drift: totalTrades 1227→1235 (+8) obwohl 16 closes heute = capital.com Reaggregation läuft weiter
- /api/metrics 2.97s response — slow, Sonnabend vs Werktag kein Unterschied, capital.com Backend ausgelastet
- Bot hat AMZN heute mit **+$13.68** realisiert — bester Trade des Tages!
- MSTR $-3.91 im BUY trotz vorher +$3.72 im SELL — Bot hat die Gewinn-Chance verpasst