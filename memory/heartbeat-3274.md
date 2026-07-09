# Heartbeat #3274 — 2026-06-27 05:56 UTC (07:56 Berlin Sa)

## 🔴 API-DEGRADATION PERSISTENZ (unverändert seit #3273)

**30min seit #3273 (05:26 UTC):** capital.com Backend bleibt kaputt. KEINE Erholung.

### API-Status (Truth, 05:56 UTC)
| Endpoint | Status | Wert | Δ vs #3273 | Bewertung |
|---|---|---|---|---|
| `/api/health` | 200 OK (95ms) | `{"status":"ok"}` | +15ms | ✅ Läuft |
| `/api/trades` | 200 OK (300ms) | `count:0, hasSession:true` | stabil | ✅ Session-Flag aktiv, 0 open |
| `/api/balance` | 200 OK (335ms) | **`balance:null, hasSession:true`** | UNVERÄNDERT | 🚨 NULL seit #3273 |
| `/api/metrics` | 200 OK (**16.598s!**) | `source:"none"`, alles 0 | ⬆️ **16.6s statt ~80ms!** | 🚨 TIMEOUT-PATTERN |
| `/api/closed-trades?days=7` | **502** (660ms) | "error code: 502" | UNVERÄNDERT | 🚨 Backend-Crash |
| `/api/closed-trades?days=1` | **502** (327ms) | "error code: 502" | UNVERÄNDERT | 🚨 |
| `/api/closed-trades?days=30` | **502** (2.0s) | "error code: 502" | UNVERÄNDERT | 🚨 |
| `/` (Dashboard) | 200 HTML | Vite SPA | stabil | ✅ Frontend |

### 🆕 NEUE BEOBACHTUNG: `/api/metrics` Response Time Explosion
- #3272 (04:56): ~80ms
- #3273 (05:26): ~200-500ms (geschätzt)
- #3274 (05:56): **16.598 Sekunden** (208× langsamer!)
- → Vermutung: capital.com API-Call mit ~15-20s Timeout läuft ins Leere → Backend wartet vollen Timeout → antwortet dann mit leerem `source:"none"`

### Bot-Status
- **Open Positions:** 0 (FLAT seit ~62.7h = 2.6 Tage, seit 2026-06-24 15:14:26 UTC)
- **Letzter bekannter Balance:** $773.35 (aus #3272, jetzt nicht mehr abrufbar)
- **Money-Risk jetzt:** ⚪ KEIN (Bot FLAT, keine offenen Positionen)
- **Implizite Auto-Pause:** Datenverlust = Bot kann nicht handeln = safe per Konstruktionsfehler

### Diff vs #3273 (05:26 UTC, vor 30min)
- 🔴 KEINE Erholung in 30min — Degradation stabil
- 🔴 metrics Response Time **16.6s** (deutet auf capital.com Timeout-Pattern)
- 🟢 Frontend (Vite SPA) lädt weiter
- 🟢 Health + Trades Endpoints normal

### Diagnose-Hypothese
**Wahrscheinlichste Ursache:** capital.com Session-Token komplett abgelaufen + Refresh-Mechanismus versagt:
1. Session-Refresh call → capital.com returns 401 oder timeout
2. Backend wirft unbehandelte Exception → 502 für closed-trades
3. Backend antwortet mit `balance:null` + leeren metrics (default-Fallback)
4. /api/metrics versucht aktiv capital.com zu erreichen → wartet 16.6s → timeout → fallback
5. /api/balance nutzt gecachte Session ohne Retry → schneller null (335ms)
6. /api/closed-trades hat keine Fallback-Behandlung → 502

**Sekundäre Hypothese:** capital.com API-Änderung (z.B. Endpoint umgezogen, Format geändert). Aber: 16.6s Timeout deutet auf "Connection/Read-Timeout" hin, nicht auf "Endpoint nicht gefunden" (das wäre schneller).

### Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline, Standing Rule, kein User-Notify möglich.
Samstag früh 07:56 Berlin — Wochenende.

### Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE)
→ DOKUMENTIERT in SESSION-STATE.md + heartbeat-state.json
→ **Prio-1 bei User-Return:** Backend capital.com Session-Refresh debuggen
   - capital.com API-Health checken (Status-Page?)
   - Bot-Prozess neustarten (oft reicht das für Session-Reset)
   - Code-Pfad für Session-Refresh reviewen

### Open Items (aktualisiert)
1. 🚨 **API-DEGRADATION PERSISTIERT** (Tag 1) — capital.com Session verloren
2. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
3. Auto-Stop implementieren (DD > 20%)
4. TP-Bug fixen (AMD/META)
5. MSTR hard-blacklisten (8/8 Loss 7d)

## Next
Auto-Check in 30min (HB #3275). Erwartung: Degradation bleibt. Wenn Session-Reset (z.B. automatischer Cron-Refresh alle 1h) greift, kann es sich erholen — sonst wartet auf User-Return.