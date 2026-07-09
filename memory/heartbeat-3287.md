# Heartbeat #3287 — 2026-06-27 14:26 UTC (Samstag Nachmittag, Berlin 16:26)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag Nachmittag → kein User-Notify.

## 🚨 API-Status: Vollausfall hält an (unverändert seit #3286)

| Endpoint | Code | Time | Status |
|---|---|---|---|
| `/api/health` | 200 | 79ms | ✅ OK (Backend lebt) |
| `/api/trades` | 000 | 8.0s | 🚨 timeout |
| `/api/balance` | 000 | 8.0s | 🚨 timeout |
| `/api/metrics` | 000 | 8.0s | 🚨 timeout |
| `/api/open-trades` | 000 | 8.0s | 🚨 timeout |
| `/api/closed-trades` | 000 | 8.0s | 🚨 timeout |

**Bild:** Identisch zu #3285/#3286. Backend lebt, aber ALLE capital.com-Datenendpoints hängen jetzt ~9h ununterbrochen (letzter Strohfeuer in #3284 war 30min Recovery).

## Money-Risk (unverändert)

🟡 **GELB** (8 Positionen offen seit 22.06, ~$3.8k Notional, +$8.34 unrealized, **NULL Live-Visibility**)

- Weekend-Märkte geschlossen (Samstag Nachmittag US/EU)
- Kein Auto-Stop, könnte Mo 29.06 mit Lücke öffnen
- Last known Stand: +$8.34 unrealized auf $3.8k Notional = +0.22% (marginal)

## Was ich NICHT weiß (unverändert)

- Ob Positionen seit 13:58 geschlossen/geöffnet wurden
- Ob Margin-Calls drohen (5x Hebel auf $773 Balance)
- Ob capital.com API überhaupt noch antwortet

## Was ich TUN KANN (nichts, korrekt)

- ❌ Kein User-Notify (OBSERVE-MODE + Weekend)
- ❌ Keine Auto-Close-Orders (Trading-Entscheidung)
- ❌ Kein Backend-Restart (würde Sessions killen)
- ❌ Kein GitHub-Push (kein Review möglich)

## Prio-Backlog (unverändert)

1. 🚨 State-File-Tracking reparieren
2. 🚨 MSTR-Position prüfen (sollte blacklisted sein)
3. 🚨 capital.com Session-Refresh debuggen
4. 🚨 TP-Bug untersuchen
5. 🚨 Auto-Stop implementieren (DD > 20% jetzt 6 Tage)
6. 🚨 GitHub PAT rotieren (SECURITY)

## Action
→ HEARTBEAT_OK (kein User-Notify)
→ heartbeat-state.json aktualisiert (Status unverändert)
→ Auto-Check in 30min (HB #3288)
