# Heartbeat #3286 — 2026-06-27 13:58 UTC (Samstag Nachmittag, Berlin 15:58)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag Nachmittag → kein User-Notify.

## 🚨 API-Status: Vollausfall hält an

Sequential retry mit 20s Timeout + zusätzliche Endpoint-Probe:

| Endpoint | Code | Time | Status |
|---|---|---|---|
| `/api/health` | 200 | 65ms | ✅ OK (Backend lebt) |
| `/api/trades` | 000 | 20.0s | 🚨 timeout |
| `/api/balance` | 000 | 20.0s | 🚨 timeout |
| `/api/metrics` | 000 | 20.0s | 🚨 timeout |
| `/api/open-trades` | 000 | 20.0s | 🚨 timeout |
| `/api/closed-trades?days=7` | 000 | 20.0s | 🚨 timeout |
| `/api/overview` | 000 | 6.0s | 🚨 timeout |
| `/api/bot/health` | 000 | 6.0s | 🚨 timeout |
| `/api/vix` | 404 | 66ms | ❌ doesn't exist |
| `/api/signals` | 404 | 58ms | ❌ doesn't exist |
| `/api/config` | 404 | 65ms | ❌ doesn't exist |
| `/api/status` | 404 | 57ms | ❌ doesn't exist |
| `/api/portfolio` | 404 | 64ms | ❌ doesn't exist |
| `/` (root, dashboard) | 200 | 71ms | ✅ OK (static SPA) |

**Bild:** Identisch zu #3285. Backend-Prozess lebt (health OK, dashboard root OK), aber **ALLE capital.com-Datenendpoints hängen seit ~8h** (teilweise Recovery in #3284 war Strohfeuer, hält nicht an).

## Diagnose (unverändert)

- capital.com Session komplett gestört
- Backend-Routes für trades/balance/metrics/open-trades/closed-trades/overview machen Live-Calls, die alle hängen
- Keine DB/Cache-Fallback-Schicht (anders als z.B. health)

## Money-Risk (unverändert)

🟡 **GELB** (8 Positionen offen seit 22.06, ~$3.8k Notional, +$8.34 unrealized, **aber jetzt NULL Live-Visibility**)

- Letzter bekannter Stand von #3284: 8 Positionen, +$8.34 unrealized, 5 Tage alt
- Weekend-Märkte ruhig (Samstag Nachmittag, US-Märkte geschlossen)
- Keine Live-Daten → kann nicht beurteilen ob SL/TP gefeuert haben
- Auto-Stop nicht implementiert → Bot könnte Mo 29.06 mit Lücke öffnen

## Was ich NICHT weiß

- Ob Positionen in den letzten 30min geschlossen/geöffnet wurden
- Ob Margin-Calls drohen (kapital.com hat Hebel, $773 Balance vs $3.8k Notional = ~5x)
- Ob capital.com API überhaupt noch antwortet (nicht direkt testbar ohne auth)

## Was ich TUN KANN (nichts)

- ❌ Kein User-Notify (OBSERVE-MODE + Weekend)
- ❌ Keine Auto-Close-Orders (würde Trading-Entscheidung erfordern, dafür brauche ich Marvin)
- ❌ Kein Backend-Restart (würde aktive Sessions killen, evtl. mehr Schaden)
- ❌ Kein GitHub-Push (Marvin nicht da, kein Review)

## Prio-Backlog (unverändert, siehe #3285):

1. 🚨 State-File-Tracking reparieren
2. 🚨 MSTR-Position prüfen (sollte blacklisted sein)
3. 🚨 capital.com Session-Refresh debuggen
4. 🚨 TP-Bug untersuchen
5. 🚨 Auto-Stop implementieren (DD > 20% jetzt 6 Tage)
6. 🚨 GitHub PAT rotieren (SECURITY)

## Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE + Weekend)
→ heartbeat-state.json aktualisiert (Total Outage Status bleibt)
→ Auto-Check in 30min (HB #3287)