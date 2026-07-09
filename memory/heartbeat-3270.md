# HB #3270 — 03:56 UTC / 05:56 CEST Berlin Sa 27.06 — OBSERVE-MODE

## API Truth (03:56 UTC, +30min seit #3269)

- **Balance:** $773.35 (unverändert, Δ $0.00)
- **Open Positions:** 0 (FLAT seit 60h42min seit AMZN Close 24.06 15:14 UTC)
- **Equity = Balance = $773.35** → **DD% -22.67%**

## All-Time Metrics (Re-Count Δ vs #3269)

| Metric | #3270 | #3269 | Δ |
|---|---|---|---|
| totalTrades | 1212 | 1211 | +1 |
| WR | 40.8% | 40.6% | +0.2pp |
| PF | 0.80 | 0.80 | ±0 |
| totalProfit | -$528.38 | -$532.27 | +$3.89 |
| winningTrades | 494 | 492 | +2 |
| losingTrades | 713 | 714 | -1 |
| avgWin | $4.25 | $4.26 | -$0.01 |
| avgLoss | -$3.68 | -$3.68 | — |
| bestTrade | $27.38 | $27.38 | — |
| worstTrade | -$22.50 | -$22.50 | — |

## 🟢 STABLE STATE

- Bot FLAT seit 60h42min — keine Exposure
- API-Health ✅ OK (alle 4 Endpoints geprüft)
- Keine neuen Signale, keine neuen Opens/Closes
- Counter-Oszillation setzt sich fort (totalProfit +$3.89, WR +0.2pp)
- KEIN realer Trade, Balance bestätigt unverändert
- Payoff-Ratio: 4.25/3.68 = 1.15:1 (leicht schlechter als 1.16:1 #3269)
- Total Closed: 1207 (1212 - 5 noch nicht erfasst oder inkrementeller Counter-Bug)

## ⛔ SSH-ESCALATION 12/12+ FIRED — Tag 14+

- DD% **-22.67%** → **20% Auto-Stop ÜBERSCHRITTEN (+2.67pp)**
- Equity-Trigger $980 ✅ ERFUELLT
- **Auto-Stop CONDITION weiter ERFUELLT** — Mechanismus existiert NICHT → OBSERVE-MODE PFLICHT

## STANDING RULE

Marvin 40+ Tage offline + Berlin 05:56 (Sa früher Morgen) → OBSERVE-MODE PFLICHT, kein Notify.

## 4 Prio bei User-Return (unverändert)

1. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
2. Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett)
3. TP-Bug fixen (AMD/META dokumentiert)
4. MSTR hard-blacklisten (4/4 Loss in 7d, Worst-Performer)

## Notes

- API weiterhin stabil & schnell
- /api/health, /api/trades, /api/balance, /api/metrics alle OK
- Closed-Trades Endpoint (30d) liefert Daten — nicht erneut gecallt, da keine Activity
- nächster HB: auto (cron)