# Heartbeat #3261 — 2026-06-26 20:56 UTC (22:56 CEST Berlin Fr)

**Cron-Event — OBSERVE-MODE, kein User-Notify**
Marvin 40+ Tage offline → Standing Rule aktiv, kein Notify.

## API-Snapshot (20:56 UTC)

| Endpoint | Status |
|---|---|
| `/api/health` | ✅ 200 OK (82ms) |
| `/api/balance` | $773.35 (hasSession: true) |
| `/api/trades` | 0 open positions (count: 0) |
| `/api/metrics` | ✅ all-time 1224 trades, WR 40.1%, PF 0.76, totalProfit -$633.65 |
| `/api/closed-trades?days=7` | 43 trades, PF 0.48, WR 37.2%, -$92.15 |

## Trading-Bot Status

- **Balance:** $773.35 (vs Start $1000 = **-22.67%** realized) — UNVERÄNDERT seit #3260
- **Open Positions:** 0 ⚪ **BOT FLAT seit ~53h42min** (AMZN Close 24.06 15:14 UTC)
- **Net unrealized:** $0.00 (keine Exposure)
- **Equity = Balance = $773.35** → **DD% -22.67%**
- **All-time (capital.com):** 1224 trades, WR **40.1%**, PF **0.76**, totalProfit **-$633.65**
  - Counter-Drift: totalProfit -$615.73 → -$633.65 (Δ -$17.92 netto, gleichzeitig totalTrades 1220→1224 (+4))
  - **Aber Balance UNVERÄNDERT** → klassisches Backend-Reklassifizierungs-Drift, KEIN realer Trade
  - WR 40.2% → 40.1% (leichte Verschiebung, neue Losses in Counter)
  - PF 0.77 → 0.76 (Stable)
- **Best/Worst:** +$27.38 / -$22.50
- **7d:** 43 trades, PF 0.48, WR 37.2%, -$92.15 (unverändert, kein neuer Close)

## Stable State seit #3260 (~30min)

- Balance Δ $0.00 ✅
- Keine neuen Signale, keine neuen Opens/Closes
- API-Health ✅ OK alle Endpoints konsistent
- Closed-trades 24h: 0 ✅
- Bot FLAT-Duration: 53.20h → 53h42min (+22min seit #3260)

## Alerts (kein Notify — Standing Rule)

- 🟢 **Bot FLAT seit ~53h42min** — keine Risiko-Exposure
- 🟢 **Balance stabil** — Counter-Drift ohne realen Trade-Impact
- 🟡 **7d PF 0.48** — Weekly-Window strukturell rot
- 🟡 **Counter-Drift verstärkt** (totalTrades +4, totalProfit -$17.92 ohne Balance-Impact) — Datenqualität-Thema
- ⛔ **DD% -22.67% → 20% Auto-Stop ÜBERSCHRITTEN (+2.67pp)** — Tag 14+
- 🚨 **GitHub PAT hardcoded (Tag 14+, NICHT rotiert)** — KRITISCH Security

## Standing Rule

Marvin 40+ Tage offline + Berlin 22:56 (Fr später Abend) → OBSERVE-MODE PFLICHT, kein Notify.

## 4 Prio bei User-Return (unverändert)

1. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
2. Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett)
3. TP-Bug fixen (AMD/META dokumentiert)
4. MSTR hard-blacklisten (4/4 Loss in 7d, Worst-Performer)

---
*Heartbeat #3261 — 2026-06-26 20:56 UTC — stable flat state, counter-drift intensiviert.*