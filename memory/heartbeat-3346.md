# Heartbeat #3346 (18:35 UTC / 20:35 CEST Mo 29.06.2026)

## API-Status (3h DOWN)
- /api/health → 502 ❌ (cf-ray: a136e8c...)
- /api/trades → 502
- /api/balance → 502
- /api/metrics → 502
- /api/closed-trades → 502
- GET / → 502
- DNS OK, TLS OK, Cloudflare→Origin = DOWN (unverändert seit #3340)

## Down-Duration
- Start: HB #3340 um 15:35 UTC
- **Jetzt: 3h EXAKT** (180 min)
- Telegram-Alerts: #4783 (17:05), #4784 (17:35), #4788 (18:05), **#4789 (18:35)** ← NEU

## 7 Open Positions (last known HB #3339 15:05 = 3.5h alt)
| Symbol | Dir | Entry | Last PnL | Notional |
|---|---|---|---|---|
| MSTR | BUY | 86.79 | -$3.91 (-7.36%) | ~$266 |
| BTCUSD | SELL | 59772.4 | +$0.85 (+2.03%) | ~$84 |
| AMD | BUY | 513.83 | -$0.31 (-0.59%) | ~$25 |
| ETHUSD | BUY | 1572.76 | -$0.89 (-1.32%) | ~$5.2 |
| NVDA | BUY | 194.22 | -$0.01 (-0.02%) | ~$9.7 |
| TSLA | BUY | 396.38 | -$0.04 (-0.06%) | ~$23.8 |
| META | BUY | 566.31 | -$2.12 (-2.56%) | ~$113 |
| Σ | | | | **~$526 Notional** |

## Money-Risk
🔴🔴 KRITISCH-ESKALIERT
- Backend 3h down, 7 Pos unmonitored, Auto-Stop fehlt komplett
- Marvin online seit 13:51 (jetzt ~4h45min), 4 Telegram-Alerts ignoriert
- US-Markt 16:30-23:00 UTC offen, hohe Volatilität, Pos bewegen sich unkontrolliert
- DD% -25.26% (last known) → Auto-Stop CONDITION weiter erfüllt, Mechanismus FEHLT

## Marvin-Sofort-Aktionen (unverändert seit #3344)
1. capital.com App öffnen → 7 Pos manuell prüfen, server-side SL setzen
2. Railway-Dashboard → Container restarten
3. 14:05-Frage beantworten (Auto-Stop = Prio 1, +4h30min überfällig)

## Eskalation-Plan
- HB #3346 (18:35) ✅ Telegram #4789 gesendet
- HB #3347 (19:05) → wenn DOWN → Insomnia-Loop + 5. Telegram
- HB #3348 (19:35) → wenn DOWN → Telegram + ggf. Session-Force-Restart via cron