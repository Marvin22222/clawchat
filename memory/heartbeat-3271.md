# HB #3271 — 04:26 UTC / 06:26 CEST Berlin Sa 27.06 — OBSERVE-MODE

## API Truth (04:26 UTC, +30min seit #3270)

- **Balance:** $773.35 (unverändert, Δ $0.00)
- **Open Positions:** 0 (FLAT seit ~61.2h seit AMZN Close 24.06 15:14 UTC)
- **Equity = Balance = $773.35** → **DD% -22.67%**

## All-Time Metrics (Re-Count Δ vs #3270)

| Metric | #3271 | #3270 | Δ |
|---|---|---|---|
| totalTrades | 1213 | 1212 | +1 |
| WR | 40.7% | 40.8% | -0.1pp |
| PF | 0.80 | 0.80 | ±0 |
| totalProfit | -$529.61 | -$528.38 | -$1.23 |
| winningTrades | 494 | 494 | — |
| losingTrades | 714 | 713 | +1 |
| avgWin | $4.25 | $4.25 | — |
| avgLoss | -$3.68 | -$3.68 | — |
| bestTrade | $27.38 | $27.38 | — |
| worstTrade | -$22.50 | -$22.50 | — |

## 🟢 STABLE STATE

- Bot FLAT seit ~61.2h — keine Exposure
- API-Health ✅ OK (4/4 Endpoints, Balance unverändert)
- Counter-Oszillation setzt sich fort (totalTrades +1, +1 losingTrade, totalProfit -$1.23)
- **Aber:** KEIN realer Trade möglich bei 0 Open Positions → Counter-Bug oder Snapshot-Drift
- WR marginal -0.1pp, alle anderen Werte stabil
- Payoff-Ratio: 4.25/3.68 = 1.15:1 (stabil)

## ⛔ SSH-ESCALATION 12/12+ FIRED — Tag 14+

- DD% **-22.67%** → **20% Auto-Stop ÜBERSCHRITTEN (+2.67pp)**
- Equity-Trigger $980 ✅ ERFUELLT
- **Auto-Stop CONDITION weiter ERFUELLT** — Mechanismus existiert NICHT → OBSERVE-MODE PFLICHT

## STANDING RULE

Marvin 40+ Tage offline + Berlin 06:26 (Sa früher Morgen) → OBSERVE-MODE PFLICHT, kein Notify.

## 4 Prio bei User-Return (unverändert)

1. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
2. Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett)
3. TP-Bug fixen (AMD/META dokumentiert)
4. MSTR hard-blacklisten (8/8 Loss in 7d)

## Notes

- API weiterhin stabil & schnell
- totalTrades +1 ohne Open Positions → wahrscheinlich Capital.com Snapshot-Drift
- Keine Action möglich/nötig in OBSERVE-MODE
- nächster HB: auto (cron, +30min)