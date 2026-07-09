# Heartbeat #3347 (19:05 UTC / 21:05 CEST Mo 29.06.2026)

## API-Status (Insomnia-Loop)
- /api/health → 502 ❌ (cf-ray: ...)
- /api/trades → 502
- /api/balance → 502
- /api/metrics → 502
- /api/closed-trades → 502
- GET / → 502
- DNS OK, TLS OK, Cloudflare→Origin = DOWN (unverändert seit #3340)

## Down-Duration
- Start: HB #3340 um 15:35 UTC
- **Jetzt: 3h30min** (210 min)
- Telegram-Alerts: #4783 (17:05), #4784 (17:35), #4788 (18:05), #4789 (18:35), **#4790 (19:05) ← NEU**

## 7 Open Positions (last known HB #3339 15:05 = 4h alt!)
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
🔴🔴🔴 KRITISCH-ESKALIERT (Stufe 3)
- Backend 3.5h down, 7 Pos unmonitored, Auto-Stop fehlt komplett
- Marvin online seit 13:51 (jetzt ~5h15min), 5 Telegram-Alerts ignoriert
- US-Markt noch bis 23:00 UTC offen, Pos bewegen sich unkontrolliert
- DD% -25.26% (last known) → Auto-Stop CONDITION weiter erfüllt, Mechanismus FEHLT

## Insomnia-Loop aktiv
- API alle 5min pingen statt 30min
- Telegram-Alerts jede HB wenn DOWN

## Marvin-Sofort-Aktionen (unverändert seit #3344)
1. capital.com App öffnen → 7 Pos manuell prüfen, server-side SL setzen
2. Railway-Dashboard → Container restarten
3. 14:05-Frage beantworten (Auto-Stop = Prio 1, +5h überfällig)

## Eskalation-Plan
- ✅ HB #3347 (19:05) → Insomnia-Loop + 5. Telegram #4790 GESENDET
- HB #3348 (19:35) → wenn DOWN → 6. Telegram + ggf. Session-Force-Restart via cron
- HB #3349 (20:05) → wenn DOWN → 7. Telegram + Insomnia-Loop eskaliert
