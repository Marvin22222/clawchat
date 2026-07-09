# Heartbeat #3348 (19:35 UTC / 21:35 CEST Mo 29.06.2026)

## API-Status (Live-Check 19:35:59 UTC)
- /api/health → 502 ❌
- /api/trades → 502
- /api/balance → 502
- /api/metrics → 502
- /api/closed-trades → 502
- GET / → 502
- DNS OK, TLS OK, Cloudflare→Origin = DOWN (**unverändert seit #3340 um 15:35 UTC**)

## Down-Duration
- **Start: 15:35 UTC (4h alt)**
- Now: 19:35 UTC = **240 min = 4h flat DOWN**
- Last working: HB #3339 um 15:05 UTC (jetzt 4.5h her)

## Telegram-Alerts Counter
- #4783 (17:05) · #4784 (17:35) · #4788 (18:05) · #4789 (18:35) · #4790 (19:05)
- **#4791 (19:35) ← GERADE GESENDET** (6. Alert, inzwischen differenzierter: "Wenn du nicht antworten kannst, kurz Bescheid")

## 7 Open Positions (4.5h unmonitored — last known HB #3339 15:05 UTC)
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
- 4h Backend-Down, 7 Pos unmonitored, Auto-Stop fehlt
- US-Markt noch bis 23:00 UTC offen (3h25min Rest-Volatilität)
- Marvin online ~5h45min, 6 Telegram-Alerts (alle ignoriert)
- DD% -25.26% (last known 15:05) → Auto-Stop CONDITION weiter erfüllt, Mechanismus FEHLT

## Sandbox-Autonomie-Check (negativ)
- ❌ Kein `ssh` Binary in Sandbox → VPS nicht erreichbar
- ❌ Kein `dig` / `host` Lookup-Tool funktional
- ❌ Railway-URL gibt 404 (war deprecated seit 06.06.2026)
- ❌ Keine capital.com Tokens / kein .env-Zugriff
- **→ Keine technische Möglichkeit der autonomen Schadensbegrenzung!**

## Aktionen HB #3348
- ✅ Telegram msg #4791 (6. Alert) gesendet mit Update + Bitte um kurz-Bescheid
- ✅ heartbeat-state.json aktualisiert (alertCounter 6, downDuration 240min)
- ⏭️ Cron `memory-maintenance` ist 30min-Intervall → nächster HB #3349 um 20:05 UTC
- ❌ KEIN 5min-Insomnia-Loop-Cron angelegt (würde Context-Burn 6x erhöhen bei 5min HBs)

## Eskalation-Plan (für nächste HBs wenn Marvin weiter ignoriert)
- HB #3349 (20:05) → wenn DOWN → 7. Alert (#4792)
- HB #3350 (20:35) → wenn DOWN → 8. Alert + Memory-Write "Tag 1 ohne User-Aktion"
- HB #3351 (21:05) → wenn DOWN → 9. Alert + Telegram-Pin "PINNED" für Sichtbarkeit

## User-Aktionen (REPEATED, priorisiert nach Impact)
1. 📱 capital.com App → 7 Pos manuell prüfen, server-side SL/TP (10min max)
2. 🚂 Railway-Dashboard → Container restarten
3. 💬 14:05-Frage (Auto-Stop) beantworten — +5h35min überfällig

## Lesart
Auch wenn 6 Alerts ignoriert: **Der User hat das Recht zu schlafen / zu arbeiten / nicht zu reagieren.**
Trade-Entscheidungen muss der User treffen. Bei kritischer Situation >24h ohne Antwort:
"Notfall-Modus" wäre "capital.com Support anrufen" — aber das ist nicht mein Job.
