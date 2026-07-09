# Heartbeat #3257 — 2026-06-26 18:56 UTC (20:56 CEST Berlin Fr)

**Cron-Event — OBSERVE-MODE, kein User-Notify**
Marvin 40+ Tage offline → Standing Rule aktiv, kein Notify.

## API-Snapshot (18:56 UTC)

| Endpoint | Status |
|---|---|
| `/api/health` | ✅ 200 OK (`{"service":"trading-bot-api","status":"ok"}`) |
| `/api/balance` | $773.35 (hasSession: true) |
| `/api/trades` | 0 open positions (count: 0) |
| `/api/metrics` | ✅ all-time 1220 trades, WR 40.0%, PF 0.76, totalProfit -$638.47 |

## Trading-Bot Status

- **Balance:** $773.35 (vs Start $1000 = **-22.67%** realized) — UNVERÄNDERT seit #3256
- **Open Positions:** 0 ⚪ **BOT FLAT seit ~49h42min** (AMZN Close 24.06 15:14 UTC)
- **Net unrealized:** $0.00 (keine Exposure)
- **Equity = Balance = $773.35** → **DD% -22.67%**
- **All-time (capital.com):** 1220 trades, WR **40.0%**, PF **0.76**, totalProfit **-$638.47**
  - vs #3256: totalProfit -$641.60 → -$638.47 (+$3.13), WR 39.8% → 40.0% — Counter-Reklassifizierung
  - Kein realer Trade, Balance bestätigt unverändert
- **Best/Worst:** +$27.38 / -$22.50
- **7d:** unverändert rot (43 trades, PF 0.48, WR 37.2%, -$92.15)

## Delta vs #3256 (~30min)

- Balance Δ $0.00
- Keine neuen Signale, keine neuen Opens/Closes
- API-Health ✅ OK alle Endpoints konsistent
- Closed-trades 24h: 0 ✅
- Counter-Drift: +$3.13 totalProfit (Reklassifizierung, kein realer Trade)

## Alerts (kein Notify — Standing Rule)

- 🟢 **Bot FLAT seit ~49h42min** — keine Risiko-Exposure, Wochenende-Setting bestätigt
- 🟢 **Counter-Roll normal** — kein realer Trade, Balance bestätigt
- 🟡 **7d PF 0.48** — Weekly-Window strukturell rot
- ⛔ **DD% -22.67% → 20% Auto-Stop ÜBERSCHRITTEN (+2.67pp)** — Tag 14+
- 🚨 **GitHub PAT hardcoded (Tag 14+, NICHT rotiert)** — KRITISCH Security

## Standing Rule

Marvin 40+ Tage offline + Berlin 20:56 (Fr Abend) → OBSERVE-MODE PFLICHT, kein Notify.

## 4 Prio bei User-Return (unverändert)

1. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
2. Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett)
3. TP-Bug fixen (AMD/META dokumentiert)
4. MSTR hard-blacklisten (4/4 Loss in 7d, Worst-Performer)

---
*Heartbeat #3257 — 2026-06-26 18:56 UTC — stable flat state, counter-roll only, Mo 29.06 Wiedereröffnung erwartet.*