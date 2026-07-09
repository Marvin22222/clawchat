# HB #3269 — 03:26 UTC / 05:26 CEST Berlin Sa 27.06 — OBSERVE-MODE

## API Truth (03:26 UTC, +30min seit #3268)

- **Balance:** $773.35 (unverändert, Δ $0.00)
- **Open Positions:** 0 (FLAT seit ~55h12min seit AMZN Close 24.06 15:14 UTC)
- **Equity = Balance = $773.35** → **DD% -22.67%**

## All-Time Metrics (Re-Count Δ vs #3268)

| Metric | #3269 | #3268 | Δ |
|---|---|---|---|
| totalTrades | 1211 | ~1210 | +1 |
| WR | 40.6% | ~40.3% | +0.3pp |
| PF | 0.80 | ~0.79 | +0.01 |
| totalProfit | -$532.27 | ~-$560.14 | +$27.87 |
| winningTrades | 492 | n/a | — |
| losingTrades | 714 | n/a | — |
| avgWin | $4.26 | n/a | — |
| avgLoss | -$3.68 | n/a | — |
| bestTrade | $27.38 | $27.38 | — |
| worstTrade | -$22.50 | -$22.50 | — |

## 🟢 STABLE STATE

- Bot FLAT seit ~55h12min — keine Exposure
- API-Health ✅ OK
- Keine neuen Signale, keine neuen Opens/Closes
- Metrics-Counter-Oszillation setzt sich fort (PF 0.79→0.80, WR 40.3%→40.6%, totalProfit +$27.87)
- KEIN realer Trade, Balance bestätigt unverändert
- Payoff-Ratio: 4.26/3.68 = 1.16:1 (leicht besser als 1.14:1 #3268)

## ⛔ SSH-ESCALATION 12/12+ FIRED — Tag 14+

- DD% **-22.67%** → **20% Auto-Stop ÜBERSCHRITTEN (+2.67pp)**
- Equity-Trigger $980 ✅ ERFUELLT
- **Auto-Stop CONDITION weiter ERFUELLT** — Mechanismus existiert NICHT → OBSERVE-MODE PFLICHT

## STANDING RULE

Marvin 40+ Tage offline + Berlin 05:26 (Sa früher Morgen) → OBSERVE-MODE PFLICHT, kein Notify.

## 4 Prio bei User-Return (unverändert)

1. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
2. Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett)
3. TP-Bug fixen (AMD/META dokumentiert)
4. MSTR hard-blacklisten (4/4 Loss in 7d, Worst-Performer)