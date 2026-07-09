# Heartbeat #3281 — 2026-06-27 10:26 UTC (Samstag Mittag)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag 12:26 Berlin → kein User-Notify.

## Trading Bot Status
- 🟢 **/api/health**: 200 OK, 74ms — stabil
- 🔴 **/api/trades**: HTTP 000, 8.001s Timeout — NEU (vor #3281: 167ms OK)
- 🔴 **/api/balance**: HTTP 000, 8.002s Timeout — NEU (vor #3281: 187ms, balance:null)
- 🔴 **/api/metrics**: HTTP 000, 8.001s Timeout — NEU (vor #3281: 70ms, source:none)
- 🔴 **/api/closed-trades?days=7**: HTTP 000, 8.001s Timeout — NEU (vor #3281: 502, 64ms)
- 🔴 **/api/open-trades**: HTTP 000, 8.001s Timeout — NEU (vor #3281: 180ms OK)
- 🟢 **Open Positions**: 0 (FLAT seit 2026-06-24 15:14 UTC, 67h12min)
- 🟢 **Money Risk**: GRÜN (keine Exposure, Bot steht still)
- 🟢 **Frontend**: erreichbar (Health OK, andere Endpoints blockiert)

## Diff vs HB #3280 (09:57 UTC, vor 30min)
- 🚨🚨 **DEUTLICHE VERSCHLECHTERUNG**: alle Daten-Endpoints jetzt TIMEOUT statt schnell-leer/502
- 🚨 trades: 167ms → 8s Timeout
- 🚨 balance: 187ms → 8s Timeout
- 🚨 metrics: 70ms → 8s Timeout
- 🚨 closed-trades: 502 (64ms) → 8s Timeout
- 🚨 open-trades: 180ms → 8s Timeout
- 🟢 health: 167ms → 74ms (schneller, normal)

**3-fach verifiziert:** 3 Test-Runs in den letzten 2min, alle zeigen 5-8s Timeouts konsistent.

## Diagnose
- Vorher: Daten-Endpoints antworteten schnell-leer (balance:null, source:none) oder schnell-502
- JETZT: Alle Daten-Endpoints hängen mit harten Timeouts
- Möglich: capital.com API jetzt komplett unerreichbar (statt nur Session-Token ungültig)
- Alternative: Backend-Worker-Pool überlastet durch hängende Session-Refresh-Calls
- Cloudflare-Proxy weiter funktional (health OK)

**Money-Risk bleibt GRÜN** weil Bot FLAT ist und keine neuen Entries platziert.

## Prio-Backlog
1. 🚨 capital.com Session-Refresh debuggen + Backend Timeouts (NEU seit #3281)
2. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
3. Auto-Stop implementieren (DD > 20%)
4. TP-Bug fixen (AMD/META)
5. MSTR hard-blacklisten (8/8 Loss 7d)

## Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE)
→ SESSION-STATE.md aktualisiert
→ memory/2026-06-27.md aktualisiert
→ Auto-Check in 30min (HB #3282)