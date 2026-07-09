# Heartbeat #3288 — 2026-06-27 14:56 UTC (Samstag Nachmittag, Berlin 16:56)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag Nachmittag → kein User-Notify.

## 🚨 API-Status: Vollausfall unverändert (Tag 1, +9.5h seit erstem Strohfeuer #3273)

| Endpoint | Code | Time | Status |
|---|---|---|---|
| `/api/health` | 200 | 114ms | ✅ OK (Backend lebt) |
| `/api/trades` | 000 | 5.0s | 🚨 timeout (vs 200 in #3284!) |
| `/api/balance` | 000 | 5.0s | 🚨 timeout |
| `/api/metrics` | 000 | 5.0s | 🚨 timeout |
| `/api/open-trades` | 000 | 5.0s | 🚨 timeout |
| `/api/closed-trades?days=7` | 000 | 5.0s | 🚨 timeout |

**Bild:** Identisch zu #3287. Backend lebt (health OK), aber ALLE capital.com-Datenendpoints hängen ununterbrochen.

**Wichtig:** Auch `/api/trades` (das in #3284 noch 8 Positionen lieferte) antwortet jetzt mit Timeout. Letzter bekannter Live-Stand bleibt **#3284 12:56 UTC**.

## Money-Risk (unverändert)

🟡 **GELB** (8 Positionen offen seit 22.06, ~$3.8k Notional, +$8.34 unrealized, **NULL Live-Visibility jetzt 2h+**)

- Weekend-Märkte geschlossen (Sa Nachmittag US/EU) → keine Trigger erwartet
- Letzter bekannter Stand: 8 Pos (MSTR/NVDA/AMD/BTCUSD/AMZN/META/ETHUSD/AAPL), +$8.34 unrealized
- 5x Hebel auf $773 Balance → theoretisch Margin-Risk, aber Wochenende = keine Volatilität
- Mo 29.06 14:30 UTC = US-Markt-Open → kritischer Punkt (Auto-Stop fehlt!)

## Was ich NICHT weiß (unverändert)

- Ob Positionen seit 13:58 geschlossen/geöffnet wurden
- Ob Margin-Calls drohen
- Ob capital.com Session je recovert (oder Backend komplett restart braucht)

## Sofort-Aktionen bei User-Return (Priorität)

1. **capital.com Session manuell refreshen** (Browser Login) ODER Backend neustarten
2. **Auto-Stop HARD implementieren** vor Mo 29.06 Marktöffnung!
3. **State-File-Tracking reparieren** (HB #3284 Bug: 8 Pos versteckt)
4. **MSTR-Position manuell prüfen** (sollte blacklisted sein)
5. **TP-Bug untersuchen** (5 Tage alte Positionen ohne TP)
6. **Backend-Logs checken** warum jeder Endpoint timed
7. **GitHub PAT rotieren** (SECURITY, Tag 14+)

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ Nächster Auto-Check HB #3289 in ~30min