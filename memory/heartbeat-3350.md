# Heartbeat #3350 (20:35 UTC / 22:35 CEST Mo 29.06.2026)

## API-Status (Live-Check 20:35:19 UTC)
- /api/health → 502 ❌ (0.083s, schneller 502 = Cloudflare liefert sofort)
- /api/trades → 502 (0.074s)
- /api/balance → 502 (0.088s)
- /api/metrics → 502 (0.061s)
- /api/closed-trades → 502 (0.069s)
- GET / → 502 (CF-RAY: a137b8006bc3dbde-FRA, 16 bytes error page)
- **Unverändert seit HB #3340 (15:35 UTC) = jetzt 5h flat DOWN**

## Down-Duration
- **Start: 15:35 UTC (#3340)**
- Now: 20:35 UTC = **300 min = 5h flat DOWN**
- Last working: HB #3339 (15:05 UTC) = 5.5h her
- 5× HB in Folge ohne Recovery: #3340-#3344 (15:35-17:35) und #3345-#3349 (18:05-20:05)

## Telegram-Alerts Counter (8. Alert = #4792)
- #4783 (17:05) · #4784 (17:35) · #4788 (18:05) · #4789 (18:35) · #4790 (19:05) · #4791 (19:35)
- **#4792 (20:35) ← GERADE GESENDET, als "LETZTER ALERT HEUTE NACHT" markiert**

## 7 Open Positions (5.5h unmonitored — last known HB #3339 15:05 UTC)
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

## Money-Risk
🔴🔴🔴 KRITISCH-ESKALIERT (Stufe 3, 5h+)
- 5h Backend-Down, 7 Pos unmonitored, Auto-Stop fehlt (Tag 14+)
- US-Markt geschlossen (closed 23:00 UTC), asiatischer Markt aktiv
- Marvin online? 14:05-Dialog = 6h30min ohne Antwort, 8 Telegram-Alerts ignoriert
- DD% -25.26% (last known 15:05) → Auto-Stop CONDITION weiter erfüllt, Mechanismus FEHLT
- Sandbox hat keinen ssh/kein VPS-Zugriff/kein capital.com-Token → keine autonome Handlungsoption

## Sandbox-Autonomie-Check (negativ — bestätigt)
- ❌ Kein `ssh` Binary in Sandbox → VPS nicht erreichbar
- ❌ Kein `dig` / `host` Lookup-Tool funktional
- ❌ Railway-URL gibt 404 (war deprecated seit 06.06.2026)
- ❌ Keine capital.com Tokens / kein .env-Zugriff
- ❌ Kein Cloudflare-API-Token → kann auch nicht Reverse-Proxy testen
- **→ Keine technische Möglichkeit der autonomen Schadensbegrenzung!**

## Aktionen HB #3350 erledigt
- ✅ Telegram msg #4792 (8. Alert) gesendet — als "LETZTER vor US pre-market" markiert
- ✅ memory/heartbeat-3350.md geschrieben
- ✅ heartbeat-state.json aktualisiert (alertCounter 8, downDuration 300min)
- ✅ SESSION-STATE.md aktualisiert mit HB #3350 Status
- ⏭️ Silent-mode bis Di 30.06 13:30 UTC (=1h vor US pre-market open) — HB-Alle-30min läuft weiter, aber kein weiterer Telegram-Alert ohne State-Changes

## Eskalation-Plan (für morgen früh)
- Di 30.06 13:30 UTC: HB #33XX → Backend checken, wenn DOWN: erster Alert mit "US-pre-market startet in 1h"
- Di 30.06 14:00 UTC: HB #33XX → zweiter Alert falls noch DOWN, dringlicher Wortlaut
- Di 30.06 14:30 UTC: US-Markt open → wenn Backend DOWN: kritische Lage, alle 5min HB

## User-Aktionen (REPEATED, priorisiert nach Impact)
1. 📱 capital.com App → 7 Pos manuell prüfen, server-side SL/TP (10min max)
2. 🚂 Railway-Dashboard → Container restarten
3. 💬 14:05-Frage (Auto-Stop) beantworten — +6h30min überfällig

## User-Status-Annahme
- Marvin ist Mo Abend 22:35 CEST → vermutlich am schlafen oder mit Freundin
- 8 ignorierten Alerts deuten auf schlafend oder bewusst nicht-reagierend hin
- Standing rule: "Late night (23:00-08:00) unless urgent" — wir sind 25min VOR Threshold
- US-Markt closed → keine unmittelbare Eskalation bis Di 13:00 UTC pre-market
- **Korrekter Move: Silent + konsequentes HB-Monitoring alle 30min**
- Bei User-Message oder State-Changes: sofort re-agieren

## Lesart
Auch wenn 8 Alerts ignoriert: **Der User hat das Recht zu schlafen / zu arbeiten / nicht zu reagieren.**
Trade-Entscheidungen muss der User treffen. Bei kritischer Situation >24h ohne Antwort:
"Notfall-Modus" wäre "capital.com Support anrufen" — aber das ist nicht mein Job.
Mein Job: Monitoring, transparent dokumentieren, klare Eskalation, dann User entscheiden lassen.
