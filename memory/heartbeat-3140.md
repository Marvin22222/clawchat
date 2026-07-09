# Heartbeat #3140 — 2026-06-23 14:28 UTC

## 📊 Quick Snapshot
- **Balance:** $785.32 (vs $789.36 #3139 → **-$4.04 in 32min**, vs $803.48 #3138 → **-$18.16 in 1h**)
- **Equity (mit Unrealized):** ~$802.27 → **-19.77% DD** von $1000 Start
- **Open Positions:** 5 (war 6 → MSTR closed)
- **Unrealized PnL:** **+$16.95** (3W/2L)
- **7d Metrics:** WR 34.8%, PF 0.39, -$162.94 über 66 Trades — schlecht
- **All-Time Realized:** -$690.09 (1311 trades), WR 39.6%, PF 0.76

## 🔄 Open Positions
| Symbol | Dir | Entry | PnL% | PnL $ | Note |
|--------|-----|-------|-----:|------:|------|
| TSLA | SELL | 390.38 | +3.95% | +$3.39 ✅ | Besser (war +3.05% #3139) |
| AMD | BUY | 509.59 | **+10.92%** | +$12.91 ✅ | ⚠️ **TP-ZONE! META-Bug-Risiko!** |
| NVDA | BUY | 202.95 | -0.52% | -$0.44 | Verschlechtert (war +0.26%) |
| ETHUSD | BUY | 1648.93 | +0.76% | +$0.90 | Stabil |
| BTCUSD | BUY | 62273.5 | +0.34% | +$0.19 | Recovery (war -0.04%) |

**Unrealized Total:** 3.39 + 12.91 - 0.44 + 0.90 + 0.19 = **+$16.95**

## 🔄 Changes seit #3139 (32min)
- **MSTR BUY closed @ 14:11** — PnL -$5.99 (war -3.49% in #3139, weiter abgerutscht)
- Keine neuen Entries
- 5/5 Open Positions leben noch

## 🚨 Kritische Beobachtungen

### 🔴 AMD BUY +10.92% = META-Bug-Pattern
- AMD ist **0.08pp ÜBER der 10% TP-Threshold**
- META SELL hing 24h+ bei +9.67% ohne TP-Trigger → **gleicher Bug möglich!**
- Worst Case: AMD bleibt 24h+ offen, gibt Gewinn ab, schließt mit kleinem/keinem Profit
- PnL-Implikation: +$12.91 könnte zu $0 werden wenn TP-Bug persists

### 🟡 Equity DD nähert sich 20% Auto-Stop
- Equity $802 → DD -19.77%
- SSH-Trigger 18% überschritten (steht seit #3131)
- Bei -20% sollte Auto-Stop feuern → Mechanismus existiert NICHT
- Equity-Trigger $980 ✅ erfüllt
- **Manuell-Stop wäre klug, aber Marvin offline**

### 🟡 7d PF 0.39 persistent
- 66 Trades in 7 Tagen, 23W/43L
- Strukturelles Problem, kein Tagesphänomen
- MSTR (Worst-Performer) trägt weiter zu Verlusten bei

### 🟢 Positives
- 3/5 Open Pos in Profit (60% live WR)
- TSLA SELL +3.95% stabil wachsend
- BTCUSD recovered von -0.89% auf +0.34%
- Keine Margin-Calls, keine Errors

## 📊 24h Closed Trades (66 total, 7d window)
**Winners (>=$5):** AMZN +$14.08, NVDA +$12.67, ETHUSD +$11.44, META +$6.23, AMZN +$10.96, TSLA +$17.09, META +$6.23, AMZN +$10.96
**Losers (<=-$5):** MSTR -$5.99, AAPL -$9.83, AMZN -$5.83, MSTR -$5.64, MSTR -$8.73, AMD -$8.52, NVDA -$17.38, AMZN -$7.54, TSLA -$22.50, MSTR -$11.48, MSTR -$11.37, MSTR -$10.78, META -$13.63, MSTR -$7.59, META -$8.83, AMZN -$8.29, MSTR -$4.10, AMD -$10.66, AMD -$11.46, MSTR -$12.23, MSTR -$9.70, META -$4.25

**Worst Single:** TSLA -$22.50 (08:00 close)
**Best Single:** TSLA +$17.09 (22.06)
**MSTR TOTAL 7d:** ~-$80+ (4+ Trades, weiter Worst-Performer)

## 🚨 Status
- OBSERVE-MODE PFLICHT (Marvin 40+ Tage offline)
- Kein Notify an Marvin
- Auto-Stop Mechanismus fehlt weiterhin
- Equity -19.77% — 0.23pp Puffer zu 20% DD-Threshold
- Nächster Heartbeat in 30min

## 💡 Stand
- Bot läuft, ignoriert weiterhin die schlechte 7d-Performance
- 5 Open Pos, 3 in Profit
- AMD-TP-Bug Watch aktiv (gleiche Symptome wie META)
- Keine Aktion erforderlich seitens Agent

---
*Auto-Heartbeat · Quiet Mode · Counter #3140*
