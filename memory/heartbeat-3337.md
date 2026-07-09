# Heartbeat #3337 — 2026-06-29 14:05 UTC (16:05 Berlin Mo)

## 🚨 USER IST ZURÜCK — Update seit 13:59 HB (6min)

**Standing Rule gebrochen:** "Marvin 40+ Tage offline → OBSERVE" — JETZT User-Active-Mode!

## Trading Bot LIVE-Snapshot

**API-Status:** Alle 200 ✅
- /api/health: ok ✅
- /api/trades: **5 OPEN POS** +$15.42 floating kombiniert ✅
- /api/balance: **$758.42** (vs $770.22 um 01:26, **-$11.80 in 12.5h**)
- /api/closed-trades?days=1: **13 trades, PF 0.05, WR 23.1%, total -$29.68** ⚠️
- /api/metrics: 1227 trades, WR 39.2%, **PF 0.73**, totalProfit -$727.98

**DD from $1000 Start:** -24.16% → **Auto-Stop (-20%) ÜBERSCHRITTEN seit 14+ Tagen!**

## Open Positions (alle heute eröffnet zwischen 12:40-13:41 UTC)
| Symbol | Dir | Entry | Current | PnL | PnL% | Entry Time |
|---|---|---|---|---|---|---|
| AMZN | BUY | $237.63 | $242.535 | **+$9.76** | +8.93% | 13:33 |
| MSTR | SELL | $86.25 | $84.795 | **+$3.72** | +7.07% | 13:41 |
| NVDA | SELL | $193.87 | $192.845 | **+$2.21** | +2.19% | 13:39 |
| BTCUSD | SELL | $59772.4 | $59289.25 | +$0.56 | +1.34% | 12:40 |
| META | BUY | $566.31 | $565.185 | -$0.83 | -1.00% | 13:39 |
| **Σ** | | | | **+$15.42** | | |

## Heute closed (1d) — TRAGISCH
- 13 trades, 3 wins / 10 losses
- Worst: AAPL -$10.82, TSLA -$8.45, META -$2.65, NVDA -$2.04, AMZN -$1.94
- Bot hat in 19min (13:27-13:46 UTC) massiv rotiert → 10 von 13 verloren
- PF 0.05 — faktisch Money-Bleeding

## 7d Rolling Window
- 48 trades (war 45 vor 12h, +3)
- PF 0.36, WR 33.3%, -$112.57
- Worst: TSLA -$22.50, NVDA -$17.38, MSTR -$11.48

## ⚠️ Kritisches Time-Window
- **US-Markt-Open 14:30 UTC in ~25 MIN!**
- Bot hat im Pre-Market schon 13 Trades gemacht (alle aktiv getriggered)
- Mit Markt-Open → Volatilität explodiert → bot tradet vermutlich 20-40 weitere Trades in den ersten 2h
- Auto-Stop FEHLT → keine Bremse

## Money-Risk: 🟡 MITTEL (steigt)
- 5 Open Pos kombiniert ~$1,140 notional
- Combined floating +$15.42
- Today's realized -$29.68 → Net -$14.26 today
- Bot tradet unkontrolliert in volatilen Marktphasen

## Decision
**NICHT mehr OBSERVE-MODE.** Marvin ist da.
→ User-Benachrichtigung mit klarer Lage + Frage nach Auto-Stop-Prio

**Prio-1 Fragen an Marvin:**
1. Soll ich Auto-Stop einbauen (Prio-1, ~2-3h)? Hard-DD-20% Circuit-Breaker
2. Soll ich Bot jetzt PAUSIEREN bis du das OK gibst? (kill-switch)
3. Oder erstmal weiter beobachten (DEIN RISIKO — DD schon -24%)?

## Notizen
- Bot hat Crypto-Phase (28.06. 22:53 UTC) → Pre-Market (29.06. ab 12:40 UTC) sauber durchgezogen
- Counter-Drift: totalTrades 1240→1227 (-13) obwohl 13 neue closes = capital.com Reaggregation
- Standing Rule "OBSERVE bei Marvin-offline" muss auf marvinOnline umgestellt werden
- Memory-Search-Provider immer noch DOWN (kein llama-cpp) → BM25-only workaround
