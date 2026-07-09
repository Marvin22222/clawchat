# Heartbeat #3138 — 2026-06-23 13:26 UTC

## 📊 Quick Snapshot
- **Balance:** $803.48 (+$0.78 seit #3137)
- **Open Positions:** 7 (unverändert)
- **Unrealized PnL:** +$11.51 (vs +$14.50 → -$2.99)
- **All-Time Realized:** -$609.81 (1304 trades, WR 39.9%, PF 0.78)

## 🔄 Open Positions Delta (28min)
| Symbol | Dir | PnL% vor 28min | PnL% jetzt | Δ |
|--------|-----|---------------:|-----------:|---|
| AAPL | SELL | -0.49 | -1.61 | -1.12% ⚠️ |
| MSTR | SELL | +1.61 | +2.89 | +1.28% ✅ |
| AMZN | SELL | -1.76 | -3.52 | -1.76% ⚠️⚠️ |
| NVDA | BUY | -0.36 | -0.43 | -0.07% |
| ETHUSD | BUY | +0.40 | -0.23 | -0.63% ⚠️ |
| BTCUSD | BUY | -0.21 | -0.89 | -0.68% ⚠️ |
| META | SELL | +10.24 | +9.67 | -0.57% ⚠️ PERSISTS |

## 🚨 Critical Issues (unverändert)

### 1. META TP-Bug PERSISTS (24h+ offen)
- Entry: 22.06 13:37 @ $572.46, jetzt @ $559.55
- PnL: +9.67% (vorher 10.24%, jetzt wieder unter 10%)
- Trade schwankt um die 10%-TP-Schwelle herum, ohne zu triggern
- **Klares Symptom:** TP-Threshold ist `>10%` (oder `<` mit Tiefe), nicht `<=`
- Worst Case: Kurs dreht, +9.67% → SL-Hit → massiver Verlust nach 24h+ Gewinn

### 2. AMZN eskaliert
- 5h offen, jetzt -3.52% (von -1.76%)
- SELL-Position, also Long-Squeeze → wenn BTC/QQQ crasht, kann das schlimmer werden
- Kein SL-Hit bei -3.5% → vermutlich weiter Threshold (-5% oder -7%)

### 3. AAPL SELL verschlechtert
- 5h offen, von -0.49% → -1.61%
- Konsistent mit Marktschwäche heute

## 📈 Positive
- **MSTR Reversal hält**: jetzt +2.89% (vor 28min noch +1.61%)
- TSLA close 12:26 brachte +$1.19 (kleiner Win)
- Insgesamt: 25 closes heute, PnL -$58.85 (WR 40%, PF 0.45) — schlechter Tag

## 🔢 Equity-Analyse
- Start: $1000, jetzt: $803.48 (Equity unrealized ~$815)
- DD: ~-19.6% (vs SSH-Trigger -18%)
- Equity Loss: -19.65% vom Start (deutlich besser als gestern angenommene -60.4% — das war realized + unrealized kombiniert verzerrt)
- Auto-Stop ist noch **nicht** gefeuert (würde bei ~-30% triggern)

## 💡 Stand
- Standing Rule: **kein Notify an Marvin (40+ Tage offline)**
- Keine neue Aktion nötig — PERSISTS-Probleme weiter beobachten
- META bleibt der Top-Kritikal-Punkt

---
*Auto-Heartbeat · Quiet Mode · Counter #3138*