# Heartbeat #3280 — 2026-06-27 09:57 UTC (Samstag Vormittag)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag 11:27 Berlin → kein User-Notify.

## Trading Bot Status
- 🟢 **/api/health**: 200 OK, 167ms — stabil
- 🔴 **/api/balance**: HTTP 000, 8.001s Timeout — capital.com Session hängt
- 🔴 **/api/metrics**: HTTP 000, 12.001s Timeout — capital.com Session hängt
- 🔴 **/api/closed-trades?days=7**: HTTP 502, 494ms — Backend Crash (unbehandelte Exception)
- 🟢 **Open Positions**: 0 (FLAT seit 2026-06-24 15:14 UTC)
- 🟢 **Money Risk**: GRÜN (keine Exposure, Bot steht still)
- 🟢 **Frontend**: erreichbar (Health OK, andere Endpoints blockiert)

## Diff vs HB #3279 (08:56 UTC, vor 61min)
- 🟡 **Status unverändert** — Degradation stabil (kein weiterer Verfall)
- 🟡 balance: 2.13s → 8s Timeout (jetzt hartes Timeout statt langsamer Response)
- 🟡 metrics: 10.87s → 12s Timeout (jetzt hartes Timeout statt langsamer Response)
- 🟢 health: 95ms → 167ms (leichte Schwankung, normal)
- 🟢 closed-trades: 502 → 502 (gleich)
- 🟢 trades: weiterhin leer, schnelle Response

## Diagnose (unverändert)
capital.com Session-Refresh versagt. Endpoints die capital.com anfragen, blocken oder crashen:
1. `/api/balance` → Session-Refresh call → 8s Timeout → kein Fallback
2. `/api/metrics` → Session-Refresh call → 12s Timeout → kein Fallback
3. `/api/closed-trades` → unbehandelte Exception → 502
4. `/api/health` → kein capital.com Call → schnell ✅

**Money-Risk bleibt GRÜN** weil Bot FLAT ist und keine neuen Entries platziert.

## Prio-Backlog (unverändert)
1. 🚨 capital.com Session-Refresh debuggen + Backend 502 fixen
2. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
3. Auto-Stop implementieren (DD > 20%)
4. TP-Bug fixen (AMD/META)
5. MSTR hard-blacklisten (8/8 Loss 7d)

## Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE)
→ State aktualisiert
→ Auto-Check in 30min (HB #3281)

## Hinweis
Status seit HB #3279 stabil → keine Eskalation nötig. Beobachten ob Auto-Recovery (capital.com Refresh alle 1h) irgendwann greift.