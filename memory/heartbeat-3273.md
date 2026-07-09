# Heartbeat #3273 — 2026-06-27 05:26 UTC (07:26 Berlin Sa)

## 🚨 NEUER KRITISCHER ZUSTAND: API-DEGRADATION (capital.com Session verloren)

**Seit HB #3272 (vor 30min, 04:56 UTC):** Alle Trading-Bot-Metriken kollabiert!

### API-Status (Truth, 05:26 UTC)
| Endpoint | Status | Wert | Bewertung |
|---|---|---|---|
| `/api/health` | 200 OK (80ms) | `{"status":"ok"}` | ✅ Läuft |
| `/api/trades` | 200 OK | `count:0, hasSession:true` | ✅ Läuft (Session-Flag, keine Daten) |
| `/api/balance` | 200 OK | **`balance:null, hasSession:true`** | 🚨 **NULL — capital.com liefert nichts** |
| `/api/metrics` | 200 OK | **`metrics:0/0/0/0/0/0/0/0, source:"none"`** | 🚨 **LEER — keine Trade-Daten** |
| `/api/closed-trades?days=7` | **502 Bad Gateway** | "error code: 502" | 🚨 **Backend-Fehler — neu!** |
| `/api/closed-trades?days=30` | **502 Bad Gateway** | "error code: 502" | 🚨 Backend-Fehler |
| `/api/closed-trades?days=1` | **502 Bad Gateway** | "error code: 502" | 🚨 Backend-Fehler |
| `/api/status` | 404 | DEPRECATED | Normal |
| `/` (Dashboard) | 200 HTML | Vite SPA | ✅ Frontend läuft |

### Diff vs HB #3272 (04:56 UTC, vor 30min)
- ❌ **balance:** $773.35 → `null` (komplett verloren)
- ❌ **metrics:** 1090 trades, WR 40.2%, PF 0.75 → alle 0, `source:"none"`
- ❌ **closed-trades 7d:** 200 OK (43 trades) → **502 Bad Gateway**
- ✅ **trades:** 0 open (unverändert)
- ✅ **health:** 200 OK (unverändert)

→ **Innerhalb der letzten 30 Minuten** ist das capital.com-Backend kaputt gegangen. Drei Symptome (null balance, leere metrics, 502 closed-trades) deuten auf:
1. **capital.com Session abgelaufen** + Refresh-Mechanismus versagt → Backend bekommt Auth-Fehler, liefert null + 502
2. **capital.com API-Änderung** (Format, Endpoint, Auth) → Backend antwortet mit 502
3. **Backend-Code-Crash** in einem der Routes (502 deutet auf unbehandelte Exception)

### Bot-Status
- **Open Positions:** 0 (FLAT seit 62.2h = ~2.6 Tage, seit 2026-06-24 15:14:26 UTC)
- **Realized DD:** -22.67% (vs Start $1000, **Wert aus #3272**, jetzt nicht mehr abrufbar)
- **Money-Risk jetzt:** ⚪ KEIN (Bot FLAT, keine offenen Positionen)
- **Money-Risk potenziell:** 🟡 Wenn capital.com Session komplett tot ist, kann Bot keine neuen Trades platzieren — was eigentlich safe ist (Auto-Pause durch Datenverlust)

### Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline, Standing Rule, kein User-Notify möglich.
Samstag früh 07:26 Berlin — Wochenende.

### Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE)
→ DOKUMENTIERT in SESSION-STATE.md
→ **NEUE Prio-1 bei User-Return:** Backend capital.com Session-Refresh debuggen

### Open Items (aktualisiert)
1. 🚨 **NEU: API-DEGRADATION debuggen** (capital.com Session verloren, 502 closed-trades)
2. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
3. Auto-Stop implementieren (DD > 20%)
4. TP-Bug fixen (AMD/META)
5. MSTR hard-blacklisten (8/8 Loss 7d)

## Next
Auto-Check in 30min (HB #3274). Wenn Session-Reset hilft → Status normalisiert. Sonst bleibt der Fehler und wartet auf User-Return.