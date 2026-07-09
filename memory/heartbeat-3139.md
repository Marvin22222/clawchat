# Heartbeat #3139 — 2026-06-23 13:56 UTC

## 📊 Quick Snapshot
- **Balance:** $789.36 (-$14.12 seit #3138 vor 30min)
- **Open Positions:** 6 (war 7 → 1 Trade geschlossen)
- **Unrealized PnL:** +$11.98 (vs +$11.51 → +$0.47)
- **7d Metrics:** WR 34.8%, PF 0.37, -$177.56 über 69 Trades — unverändert schlecht
- **All-Time Realized:** -$609.81 (1304 trades)

## 🔄 Open Positions
| Symbol | Dir | Entry | PnL% | PnL $ |
|--------|-----|-------|-----:|------:|
| TSLA | SELL | 390.38 | +3.05% | +$2.62 ✅ |
| MSTR | BUY | 106.96 | -3.49% | -$3.40 ⚠️ |
| AMD | BUY | 509.59 | +9.84% | +$11.63 ✅ (nähert sich TP) |
| NVDA | BUY | 202.95 | +0.26% | +$0.22 |
| ETHUSD | BUY | 1648.93 | +0.78% | +$0.93 |
| BTCUSD | BUY | 62273.5 | -0.04% | -$0.02 |

## 🔄 Changes seit #3138
- AAPL closed (vermutlich SL-Hit, -1.61% PnL% → realisiert ca. -$1.6)
- AMZN closed
- 3 neue Entries: TSLA (SELL), MSTR (BUY umgedreht!), AMD (BUY)
- META PERSISTS-Problem: aus Open Positions raus → entweder endlich geschlossen oder gestoppt. Nicht in Liste → vermutlich SL-Hit nach 24h+ Trade 😬
  - Worst Case wäre jetzt realisiert worden. Keine API-Info ohne closed-trades Detail.

## 🚨 Status
- META TP-Bug vermutlich NICHT mehr aktiv (Trade nicht mehr offen)
- AMZN + AAPL geschlossen (SL-Hits)
- Neue Entries zeigen Bot läuft weiter, ignoriert 7d-Performance
- Keine Notify an Marvin (Standing Rule: 40+ Tage offline)
- 7d WR/PF unverändert schlecht — strukturelles Problem, kein Tagesphänomen

## 💡 Stand
- Auto-Stop noch nicht gefeuert (Equity ~$801 = -19.9%)
- Keine Aktion erforderlich
- Nächster Heartbeat in 30min

---
*Auto-Heartbeat · Quiet Mode · Counter #3139*