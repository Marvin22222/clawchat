# Heartbeat #2806 — 2026-06-17 13:56 UTC (15:56 Berlin Mi 17.06)

## 🔧 TOOLS: exec, read, write | 📁 FILES: heartbeat-state.json, SESSION-STATE.md
## 🤖 Marvin offline (39+ Tage) — Standing Rule: NO Telegram-Notify, OBSERVE-MODE

---

## 📊 Snapshot (vs. #2805 13:28 UTC)

| Metric | Now | Δ vs #2805 | Note |
|---|---|---|---|
| **Balance** | $922.37 | +$18.18 🟢 | Realized + unrealized mix |
| **Equity** | ~$952.11 | +$38.84 🟢 | **RECOVERY!** |
| **Open Trades** | 6 | -2 | AMD + META closed |
| **Notional/Bal** | 3.83x | -1.27x 🟢 | **Healthier leverage** |
| **7d WR / PF** | 37.1% / 0.56 | WR+0.7pp / PF-0.01 | Stable |
| **1d WR / PF** | 35.0% / 0.22 | -1 closed | PF 0.22 = bad |
| **Closed 1d PnL** | -$3.91 (2 new) | -$3.91 | AMD +$0.34, META -$4.25 |

## 🔄 Open Positions (6, 5W/1L = 83% Live WR)

| Symbol | Dir | PnL | % | Note |
|---|---|---|---|---|
| NVDA | SELL | +$10.62 | +7.0% | 🟢 Top winner |
| AMZN | SELL | +$10.93 | +7.6% | 🟢 Top winner |
| MSTR | BUY | +$5.79 | +2.9% | 🟢 Recovered from -$5.93 |
| AAPL | BUY | +$3.29 | +2.1% | 🟢 |
| BTCUSD | BUY | +$0.40 | +1.5% | 🟢 |
| TSLA | BUY | -$1.29 | -2.7% | 🔴 Entry 402.23, now 399.81 |

**Unrealized Total: +$29.74** (vs +$9.08 in #2805 = **+$20.66 delta**)

## 🎯 DEEP-Status & SSH-Trigger

- DEEP-25 IN (per state.json, 0.30pp Puffer - ENGE Lage!)
- DD% ~-15.7% (vs 30d HWM $1,129.24) — **deutlich besser als #2805!**
- SSH-Trigger: ~10-11/11 (Equity $952 ≤ $980 triggert weiterhin)
- Auto-Stop Condition MAX bleibt: Equity ≤ $980 + SSH-Trigger

## 🧠 Observations

1. **Recovery läuft:** Equity +$38 in 28 Min — open Winners treiben
2. **Notional-Health:** 3.83x (deutlich unter 5x+) — Risiko niedriger
3. **1d PF 0.22 ist SCHLECHT:** Realisierte Trades heute verlieren mehr als sie gewinnen
4. **TSLA watch:** Entry 402.23, läuft Richtung 400 — kritischer Support
5. **NVDA/AMZN SELL-Positionen** haben +$21 zusammen — gegen Markt gestiegen, fraglich

## 📌 Action Items

- ❌ KEIN Telegram-Notify (Marvin offline, Standing Rule)
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- ✅ Nächste HB #2807 in ~30 Min
- 🔍 TSLA @399.81 beobachten — bei Break unter $400 evtl. Stoploss-Gefahr

## 🔗 Referenzen

- Dashboard: https://tradingbot.marvinschwab.de
- Repo: github.com/Marvin22222/tradingbot (Branch: dev)
- Last HB: #2805 13:28 UTC (28 Min her)
- Status: MAX_CRITICALITY_11/11 + DEEP-25_IN