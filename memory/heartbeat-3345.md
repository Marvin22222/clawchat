# Heartbeat #3345 (18:05 UTC / 20:05 CEST Mo 29.06.2026)

## API-Status
- /api/health → 502 ❌ (cf-ray: a136d6f9cb4ed5cd-FRA)
- /api/trades → 502
- /api/balance → 502
- /api/metrics → 502
- /api/closed-trades → 502
- GET / → 502
- DNS OK, TLS OK, Cloudflare→Origin = DOWN

## Down-Duration
- Start: HB #3340 um 15:35 UTC
- Jetzt: 2h30min
- Telegram-Alerts: #4783 (17:05), #4784 (17:35), #4788 (18:05) — redundant

## 7 Open Positions (last known HB #3339 15:05 = 3h alt)
| Symbol | Dir | Entry | Last PnL | Notional |
|---|---|---|---|---|
| MSTR | BUY | 86.79 | -$3.91 (-7.36%) | ~$266 |
| BTCUSD | SELL | 59772.4 | +$0.85 (+2.03%) | ~$84 |
| AMD | BUY | 513.83 | -$0.31 (-0.59%) | ~$25 |
| ETHUSD | BUY | 1572.76 | -$0.89 (-1.32%) | ~$5.2 |
| NVDA | BUY | 194.22 | -$0.01 (-0.02%) | ~$9.7 |
| TSLA | BUY | 396.38 | -$0.04 (-0.06%) | ~$23.8 |
| META | BUY | 566.31 | -$2.12 (-2.56%) | ~$113 |

## Money-Risk
🔴 KRITISCH — Backend 2h30min down, 7 Pos unmonitored, Auto-Stop fehlt, Marvin 4h ohne Antwort

## Marvin-Sofort-Aktionen
1. capital.com App öffnen → 7 Pos manuell prüfen, server-side SL setzen
2. Railway-Dashboard → Container restarten
3. 14:05-Frage beantworten (Auto-Stop = Prio 1)