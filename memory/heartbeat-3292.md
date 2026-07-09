# Heartbeat #3292 — 2026-06-27 19:56 UTC (Sa 21:56 Berlin)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline + Samstag Abend → kein User-Notify.

## Trading-Bot Status

| Endpoint | Code | Status |
|---|---|---|
| `/api/health` | 200 OK | ✅ Backend lebt |
| `/api/trades` | 200 OK, `count:0, hasSession:true, trades:[]` | ⚠️ LEER (Session-Flag true, aber keine Daten) |
| `/api/metrics` | 200 OK, `source:"none"` | ⚠️ LEER (alle Werte 0) |
| `/api/balance` | 200 OK, `balance:null, hasSession:true` | ⚠️ LEER |
| `/api/closed-trades` | **502** | ❌ Bad Gateway |

## Evolution seit #3291 (90min)

Vorher: Timeouts (60s) → Jetzt: **schnelle 200-OK mit leeren Daten + 502 auf closed-trades**.
Backend lebt, Session-Flag `hasSession:true`, aber Daten-Pipeline liefert nichts. capital.com-Session vermutlich auth-technisch "ok" aber Calls stillschweigend leer/fehlerhaft.

Last confirmed live data: HB #3284 (12:56 UTC) = **~7h her**
- 8 Positionen OPEN, Notional $3,821, +$8.34 unrealized
- DD -22.67% (Auto-Stop-Schwelle -20% seit 6d überschritten)
- Alter: 5 Tage (opened 22.06)

Heute keine neue Bestätigung möglich — Visibility bleibt GELB.

## Money-Risk
🟡 GELB (unverändert)
- Weekend: keine Trigger erwartet
- Mo 29.06 14:30 UTC US-Markt-Open = **noch ~42h** (Auto-Stop HARD fehlt!)
- Hebel ~5x → Margin-Risk erst bei Marktoffnung relevant

## Repo-Status
Letzte Commits auf `dev` weiterhin aus #3284-Zeit (Backtest-Fixes, Position-Refresh). Kein Auto-Stop, kein Session-Refresh, keine State-File-Fix-Commits. Prio-Backlog unverändert.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE, Sa Abend)
→ State hochgezählt
→ Nächster HB in ~30min wenn Cron feuert