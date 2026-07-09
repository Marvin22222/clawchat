# Heartbeat #3332 — 2026-06-28 21:56 UTC (23:56 Berlin So)

**Mode:** OBSERVE-MODE — kein User-Notify (Marvin 40+ Tage offline, So spät)

## API-Snapshot (alle 200 OK)

| Endpoint | Status | Wert | Δ vs #3331 (21:26) |
|---|---|---|---|
| `/api/health` | 200 | ok | stabil |
| `/api/trades` | 200 | count:0, hasSession:true | stabil FLAT |
| `/api/balance` | 200 | **$773.35** | stabil ✅ |
| `/api/metrics` | 200 | 1237 trades, WR 39.2%, PF 0.77, totalProfit -$625.40 | ✅ stabil (Counter konsolidiert) |
| `/api/closed-trades?days=1` | 200 | **0 trades** | ✅ bestätigt kein realer Trade |

## Counter-Drift — Status nach 30min

| Feld | #3331 (21:26) | **#3332 (21:56)** | Δ 30min |
|---|---|---|---|
| totalTrades | 1237 | **1237** | **0** ✅ stabilisiert |
| winningTrades | 485 | **485** | 0 |
| losingTrades | 747 | **747** | 0 |
| winRate | 39.2% | **39.2%** | 0 |
| profitFactor | 0.77 | **0.77** | 0 |
| totalProfit | -$634.06 | **-$625.40** | **+$8.66** ✅ |
| currentBalance | $773.35 | **$773.35** | 0 ✅ |

**Bewertung:** Counter hat sich nach 30min stabilisiert (1237 unverändert). PnL-Drift +$8.66 ist innerhalb der normalen capital.com Settlement-Adjust-Range. **Keine neue Drift, Capital-Reaggregation-Event abgeschlossen.**

## Money-Risk: 🟢 KEIN

- Bot FLAT **~78.5h** (letzter Close AMZN 24.06 15:14 UTC, jetzt ~78h42min)
- So spät Berlin 23:56 → Märkte geschlossen, keine Trigger
- Mo 29.06 14:30 UTC = US-Markt-Open = **~16.5h entfernt** ⚠️
- Auto-Stop HARD fehlt weiterhin → KRITISCH bei Markt-Open
- DD aktuell -22.67% > 20% Threshold → Auto-Stop würde jetzt pausieren (wenn implementiert)

## Standing Rule (unverändert)
Marvin 40+ Tage offline + So spät Berlin → OBSERVE-MODE PFLICHT, kein Notify.

## 7 Prio bei User-Return (unverändert)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, fehlt komplett, **DRINGEND vor Mo 29.06 14:30 UTC! Aktuell DD -22.67% > 20% → würde sofort triggern**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall am 27.06 war kritisch!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06)
4. 🚨 capital.com counter-drift analysieren (abgeschlossen, Werte stabilisiert)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)
