# Heartbeat #3289 — 2026-06-27 15:26 UTC (Samstag Nachmittag, Berlin 17:26)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag später Nachmittag → kein User-Notify.

## 🚨 API-Status: Vollausfall unverändert (~10h seit Strohfeuer #3273)

| Endpoint | Code | Time | Status |
|---|---|---|---|
| `/api/health` | 200 | ~114ms | ✅ OK (Backend lebt) |
| `/api/trades` | 000 | 5.0s | 🚨 timeout (Exit 28) |
| `/api/balance` | 000 | 5.0s | 🚨 timeout |
| `/api/metrics` | 000 | 5.0s | 🚨 timeout |

**Bild:** Identisch zu #3287/#3288. Backend lebt (health 200 OK), aber ALLE capital.com-Datenendpoints hängen. **Exit Code 28 = curl timeout** (bestätigt echter Timeout, nicht z.B. DNS-Fail).

**Letzter Live-Stand:** HB #3284 12:56 UTC (vor ~2.5h).
- 8 Positionen offen (MSTR/NVDA/AMD/BTCUSD/AMZN/META/ETHUSD/AAPL)
- Total Unrealized: +$8.34, Notional: $3.8k
- Balance: $773.35, Drawdown: -22.67% (Auto-Stop-Schwelle -20% seit 6 Tagen überschritten)
- Age der Positionen: 5 Tage (opened 22.06)

## Money-Risk (unverändert)

🟡 **GELB** (8 Pos, $3.8k Notional, +$8.34 unrealized, NULL Live-Visibility 2.5h+)

- Weekend-Märkte geschlossen → keine Trigger erwartet
- Mo 29.06 14:30 UTC = US-Markt-Open → **kritischer Punkt** (Auto-Stop fehlt!)
- Hebel ~5x auf $773 Balance → Margin-Risk nur bei Marktoffnung relevant

## Was ich NICHT weiß (unverändert)

- Ob Positionen seit 12:56 geschlossen/geöffnet wurden
- Ob Margin-Calls drohen
- Ob capital.com Session je recovert

## Sofort-Aktionen bei User-Return (Priorität, unverändert)

1. **capital.com Session manuell refreshen** (Browser Login) ODER Backend neustarten
2. **Auto-Stop HARD implementieren** vor Mo 29.06 Marktöffnung!
3. **State-File-Tracking reparieren** (HB #3284 Bug: 8 Pos versteckt)
4. **MSTR-Position manuell prüfen** (sollte blacklisted sein)
5. **TP-Bug untersuchen** (5 Tage alte Positionen ohne TP)
6. **Backend-Logs checken** warum jeder Endpoint timed
7. **GitHub PAT rotieren** (SECURITY, Tag 14+)

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ Nächster Auto-Check HB #3290 in ~30min