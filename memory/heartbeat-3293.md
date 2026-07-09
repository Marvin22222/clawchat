# Heartbeat #3293 — 2026-06-27 20:26 UTC (Sa 22:26 Berlin)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline + Sa später Abend → kein User-Notify.

## ✅ API-RECOVERY (großer Unterschied zu #3292 vor 32min!)

| Endpoint | #3292 (19:56) | **#3293 (20:26)** | Trend |
|---|---|---|---|
| `/api/health` | 200 OK | **200 OK (110ms)** | ✅ stabil |
| `/api/trades` | 200, leer | **200, count:0, hasSession:true** | ✅ stabil (0 Pos = richtig) |
| `/api/balance` | balance:null | **balance:$773.35** | ✅✅ **RECOVERED!** |
| `/api/metrics` | source:"none", alle 0 | **source:"capital.com", 1251 trades, PF 0.82, WR 40.8%** | ✅✅ **RECOVERED!** |
| `/api/closed-trades` | **502 Bad Gateway** | **200, 43 trades, source:"capital.com"** | ✅✅✅ **RECOVERED von 502!** |

## 🎯 API-EVOLUTION HEUTE (volle Timeline)
1. **#3268-#3272** (gestern Abend → heute früh): alles ✅ normal
2. **#3273 05:26**: Balance null, metrics leer, closed-trades **502** → Ausfall startet
3. **#3274-#3276**: closed-trades 502, metrics schwankend (16.6s), balance null
4. **#3278-#3279**: balance 3x null, metrics leer mit source:"none"
5. **#3280 09:57**: kurz Daten da, dann direkt wieder **TIME** (alle Daten-Endpoints)
6. **#3281-#3284**: alle Daten-Endpoints TIMEOUT 5-8s
7. **#3284 12:56**: **Strohfeuer** (8 Pos Daten sichtbar, hielt <30min)
8. **#3285-#3289**: alles TIMEOUT
9. **#3290-#3291** (17-18 Uhr): Timeouts 60s (Health/Balance/Trades antworten langsam)
10. **#3292 19:56**: Mode-Shift — schnelle 200-OK aber leere Daten + 502 closed-trades
11. **#3293 20:26**: ✅ **VOLLE RECOVERY** — alles funktional mit echten Daten!

**Diagnose:** capital.com Session-Tot war temporär (Token-Refresh hing wahrscheinlich). Backend-Routes haben jetzt wieder Live-Calls die antworten. Implizite Session-Recovery im Backend hat funktioniert, oder capital.com hat serverseitig reset.

## 💰 Trading-Bot Truth (live API)

| Metrik | Wert |
|---|---|
| Balance | **$773.35** ✅ |
| Open Positions | **0** (Bot FLAT) |
| Equity | = Balance = $773.35 |
| DD% | **-22.67%** ⛔ (20% Auto-Stop überschritten) |
| Last trade | AMZN +$15.55 @ 2026-06-24 15:14:26 UTC |
| Bot FLAT seit | **77h12min** (3.22 Tage) |
| All-time trades | 1251 |
| All-time WR | 40.8% |
| All-time PF | 0.82 |
| All-time totalProfit | -$468.30 |
| Best Trade all-time | +$27.38 |
| Worst Trade all-time | -$22.50 |
| 7d | 43 trades, PF 0.48, WR 37.2%, **-$92.15** |
| 7d Avg Win | $5.22 |
| 7d Avg Loss | -$6.51 (Payoff 0.80:1) |

## 📊 METRIKS-DRIFT vs. letzte bekannte Werte (HB #3268 vor 17h)

| Metrik | #3268 | #3293 | Δ |
|---|---|---|---|
| all-time trades | 1211 | **1251** | **+40 trades** |
| all-time totalProfit | -$532.27 | **-$468.30** | **+$63.97** |
| all-time WR | 40.6% | **40.8%** | +0.2pp |
| all-time PF | 0.80 | **0.82** | +0.02 |
| Balance | $773.35 | $773.35 | $0.00 |
| 7d totalProfit | -$92.15 | -$92.15 | $0.00 |
| Last trade date | 24.06 15:14 | 24.06 15:14 | gleich |

**🔍 INTERPRETATION der Drift:**
- +40 trades, +$63.97 profit, +0.2pp WR, +0.02 PF → alles konsistent positiv
- Balance UNVERÄNDERT $773.35 → keine echten P&L-Änderungen
- 7d-Window UNVERÄNDERT → keine echten neuen Trades im 7d-Slice
- **Schlussfolgerung:** capital.com hat **historische Settlement-/Korrektur-Daten** nachgereicht oder der Counter rollt langsam hoch. KEIN realer neuer Trade.
- Vermutlich: capital.com archiviert/reklassifiziert alte "PROCESSED"-Trades anders, oder Aggregations-Window hat sich verschoben.

## 💵 Money-Risk

🟡 **GELB** (unverändert seit #3292)
- Bot FLAT seit 77h12min — keine aktuelle Exposure
- DD% -22.67% weiterhin über 20% Auto-Stop-Schwelle
- Auto-Stop Mechanismus existiert NICHT
- Mo 29.06 14:30 UTC = US-Markt-Open = **noch ~42h**
- Wochenende (Sa später Abend) → keine Trigger, Märkte geschlossen

## ⚠️ Priorität-Liste (für User-Return, AKTUALISIERT mit API-Status)

1. 🚨 **Prio-1:** Auto-Stop implementieren (DD > 20% Hard-Pause) — vor Mo 29.06 14:30 UTC!
2. 🚨 **Prio-2:** Session-Token-Refresh robuster machen (16h Session-Tot heute!)
3. 🚨 **Prio-3:** State-File-Tracking reparieren (war über 12h unsichtbar)
4. 🚨 **Prio-4:** capital.com counter-drift analysieren (+40 trades "aus dem Nichts")
5. 🚨 Prio-5: GitHub PAT rotieren (SECURITY, Tag 14+)
6. 🚨 Prio-6: TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 Prio-7: MSTR-Position manuell prüfen (sollte blacklisted sein)

## Standing Rule
Marvin 40+ Tage offline + Berlin 22:26 (Sa später Abend) → OBSERVE-MODE PFLICHT, kein Notify.

## Action
→ **HEARTBEAT_OK** (cron-event OBSERVE-MODE)
→ API-Recovery dokumentiert ✅
→ Nächster HB in ~30min wenn Cron feuert