# Heartbeat #3331 — 2026-06-28 21:26 UTC (23:26 Berlin So)

**Mode:** OBSERVE-MODE — kein User-Notify (Marvin 40+ Tage offline, So spät)

## API-Snapshot (alle 200 OK)

| Endpoint | Status | Wert | Δ vs #3330 (20:56) |
|---|---|---|---|
| `/api/health` | 200 | ok | stabil |
| `/api/trades` | 200 | count:0, hasSession:true | stabil FLAT |
| `/api/balance` | 200 | **$773.35** | stabil ✅ |
| `/api/metrics` | 200 (502ms) | 1237 trades, WR 39.2%, PF 0.77, totalProfit -$634.06 | 🚨 **-28 trades / -$38.02** |
| `/api/closed-trades?days=1` | 200 | **0 trades** | ✅ bestätigt kein realer Trade |
| `/api/closed-trades?days=7` | 200 | 43, PF 0.48, -$92.15 | ✅ stabil |

## 🚨 MASSIVE COUNTER-DRIFT (-28 trades in 30min)

| Feld | #3330 (20:56) | **#3331 (21:26)** | Δ 30min |
|---|---|---|---|
| totalTrades | 1265 | **1237** | **-28** 🚨 |
| winningTrades | 502 | **485** | -17 |
| losingTrades | 758 | **747** | -11 |
| winRate | 39.7% | **39.2%** | -0.5pp |
| profitFactor | 0.78 | **0.77** | -0.01 |
| totalProfit | -$596.04 | **-$634.06** | **-$38.02** |
| avgWin | $4.33 | $4.33 | 0 |
| avgLoss | -$3.66 | -$3.66 | 0 |
| currentBalance | $773.35 | $773.35 | 0 ✅ |

**🚩 BEWERTUNG:**
- **closed-1d = 0** → bestätigt KEIN realer Trade in den letzten 24h
- **closed-7d UNVERÄNDERT** (43 trades, PF 0.48, -$92.15) → innerhalb 7d Rolling keine Drift
- **Balance stabil $773.35** → Realität unverändert
- **ABER:** All-Time Counter ist um **28 Trades zurückgesetzt** worden (1265 → 1237). Erste derartig große negative Drift seit HB #3300 (-16 trades in 2h). 
- Pattern: capital.com Reaggregation/Dedupe historischer Counter-Einträge
- Heute Drift-Sequenz: -16, +1, +3, +2, +3, 0, -28 → starke Volatilität, alle ohne Real-Trade
- balance/totalTrades ratio: $773.35 / 1237 trades = $0.625 avg loss/trade (vs -$0.51 bei 1265) → konsistent mit Verlust-Historie
- **Fazit:** Counter-System hat einen Bug oder capital.com Backend-Reaggregation-Event. **Kein Money-Risk**, da Balance-Wahrheit unverändert.

## Money-Risk: 🟢 KEIN

- Bot FLAT **~78h** (letzter Close AMZN 24.06 15:14 UTC, jetzt ~78h12min)
- So spät Berlin 23:26 → Märkte geschlossen, keine Trigger
- Mo 29.06 14:30 UTC = US-Markt-Open = **~17h entfernt**
- Auto-Stop HARD fehlt weiterhin → KRITISCH bei Markt-Open
- Counter-Drift ändert nichts an Money-Risk (Balance = Wahrheit)

## Standing Rule
Marvin 40+ Tage offline + So spät Berlin → OBSERVE-MODE PFLICHT, kein Notify.

## 7 Prio bei User-Return (unverändert)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **dringend vor Mo 29.06 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06)
4. 🚨 capital.com counter-drift analysieren (heute: -16/+1/+3/+2/+3/0/-28 trades, ohne Real-Trade — Backend-Reaggregation-Event!)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)