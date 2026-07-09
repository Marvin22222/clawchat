# Heartbeat #3352 (21:35 UTC / 23:35 CEST Mo 29.06.2026)

## API-Status (Live-Check 21:35:57 UTC)
- /api/health → 502 ❌ (0.079s)
- /api/trades → 502 (0.060s)
- /api/balance → 502 (0.062s)
- **Weiterhin DOWN — jetzt 6h0min flat (15:35 → 21:35 UTC)**
- **+30min seit HB #3351 (21:05) — weiter flach 502, kein Recovery**

## Down-Duration
- **Start: 15:35 UTC (HB #3340, jetzt #3352)**
- Now: 21:35 UTC = **360 min = 6h flat DOWN**
- Last working: HB #3339 (15:05 UTC) = 6h30min her
- 6× HB in Folge ohne Recovery: #3344-#3347 + #3350 + #3351 + #3352

## Silent-Mode Status
- ✅ Active since HB #3350 (20:35)
- Until: Di 30.06 13:30 UTC (= 16h entfernt)
- Reason: "Letzter Alert #4792 vor US pre-market"
- ✅ Kein weiterer Telegram-Alert (8 Telegram-Messages bereits)

## 7 Open Positions Status (unverändert, ~6h unmonitored)
| Symbol | Dir | Entry | Last PnL (15:05 UTC) | Notional |
|---|---|---|---|---|
| MSTR | BUY | 86.79 | -$3.91 (-7.36%) ⚠️ | ~$266 |
| BTCUSD | SELL | 59772.4 | +$0.85 (+2.03%) | ~$84 |
| AMD | BUY | 513.83 | -$0.31 (-0.59%) | ~$25 |
| ETHUSD | BUY | 1572.76 | -$0.89 (-1.32%) | ~$5.2 |
| NVDA | BUY | 194.22 | -$0.01 (-0.02%) | ~$9.7 |
| TSLA | BUY | 396.38 | -$0.04 (-0.06%) | ~$23.8 |
| META | BUY | 566.31 | -$2.12 (-2.56%) | ~$113 |
| Σ | | | | **~$526 Notional** |

Last known Balance: $753.82, Equity = $747.39, DD% -25.26%

## Aktionen HB #3352 erledigt
- ✅ API Health-Check (3 Endpoints, alle 502)
- ✅ Down-Duration berechnet: 360min = 6h flat
- ✅ memory/heartbeat-3352.md geschrieben
- ✅ heartbeat-state.json aktualisiert (downDuration 360min)
- ✅ Silent-Mode respektiert: KEIN Telegram-Alert
- ⏭️ Erinnerung: nächste HB in 30min (21:35 war jetzt, also nächste 22:05 UTC)

## User-Aktionen (DRINGEND, priorisiert)
1. 📱 capital.com App → 7 Pos manuell prüfen, server-side SL/TP setzen
2. 🚂 Railway-Dashboard → Container restarten
3. 💬 14:05-Frage (Auto-Stop) beantworten — 7h35min überfällig

## User-Status-Annahme (unverändert)
- Berlin 23:35 CEST → sehr spät, Marvin vermutlich schlafend
- 8 ignorierten Alerts → klares "do not disturb"-Signal
- Konsequenz: Silent-Mode halten bis User sich meldet ODER US-pre-market Di 13:30 UTC
- US-Markt closed, asiatischer Markt dünn → keine unmittelbare Eskalation

## Memo für nächste HB (#3353 um 22:05 UTC)
- Wieder API checken
- Wenn immer noch DOWN: silent weiter, kein Alert
- Wenn UP: Sofort-Alert! "Backend RECOVERED um HH:MM UTC, war 6h+ down"
- Wenn RECOVERY zwischen jetzt und 22:05: Telegram-msg
