# Heartbeat #3356 (00:05 UTC / 02:05 CEST Di 30.06.2026)

## API-Status (Live-Check 00:05:26 UTC)
- /api/health → 502 ❌ (0.066s)
- /api/trades → 502 (0.063s)
- /api/balance → 502 (0.064s)
- Body: `error code: 502`
- **Weiterhin DOWN — jetzt 8h30min flat (15:35 → 00:05 UTC)**

## Down-Duration
- **Start: 15:35 UTC (HB #3340)**
- Now: 00:05 UTC = **510 min = 8h30min flat DOWN**
- Last working: HB #3339 (15:05 UTC) = 9h0min her
- Tagesgrenze überschritten: jetzt Di 30.06 (war gestern Mo 29.06 down-gegangen)

## Silent-Mode Status
- ✅ Active until Di 30.06 13:30 UTC (= 13h25min entfernt)
- ✅ Kein Telegram-Alert (8 verschickt gestern, alle ignoriert)
- ✅ HB-Monitoring läuft weiter alle 30min

## 7 Open Positions (9h unmonitored — last known HB #3339 15:05 UTC)
| Symbol | Dir | Entry | Last PnL | Notional |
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

## Markt-Kontext (00:05 UTC)
- US-Markt: closed (closed Mo 29.06 um 23:00 UTC = ~1h05min her)
- Asiatischer Markt: dünn aktiv (Tokyo/Hongkong)
- Crypto (24/7): BTC leicht grün, ETH stabil
- Risiko: MSTR-Short-Interest hoch, könnte heute Di bei US-open drücken
- 13h25min bis Silent-Mode-Ende (13:30 UTC Di) = US-pre-market startet ~14:00 UTC

## Aktionen HB #3356 erledigt
- ✅ API Health-Check (3 Endpoints, alle 502)
- ✅ Down-Duration berechnet: 510min = 8h30min
- ✅ memory/heartbeat-3356.md geschrieben
- ✅ heartbeat-state.json aktualisiert (downDuration 510min, lastCheckedUTC 00:05)
- ✅ Silent-Mode respektiert: KEIN Telegram-Alert
- ⏭️ Erinnerung: nächste HB in 30min (00:35 UTC)

## User-Aktionen (DRINGEND, priorisiert — beim Aufwachen)
1. 📱 capital.com App → 7 Pos manuell prüfen, server-side SL/TP setzen (MSTR besonders beachten!)
2. 🚂 Railway-Dashboard → Container restarten, Logs checken
3. 💬 14:05-Frage (Auto-Stop) beantworten — jetzt 10h überfällig

## User-Status-Annahme
- Berlin 02:05 CEST → mitten in der Nacht, Marvin definitiv schlafend
- 8+ ignorierten Alerts → klares Signal "do not disturb"
- Konsequenz: Silent-Mode halten bis User sich meldet ODER pre-market Di 13:30 UTC
- Nächste Eskalation wenn DOWN bleibt: HB um 13:30 UTC (pre-market), Telegram-Alert

## Memo für nächste HB (#3357 um 00:35 UTC)
- API checken — wenn UP: Sofort-Alert! "Backend RECOVERED nach 9h+ downtime"
- Wenn DOWN: silent weiter, kein Alert, state updaten
- Wenn Recovery: Telegram-Msg mit Timestamp + duration + nächste Checks