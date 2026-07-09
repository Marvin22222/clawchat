# HB #3290 — 2026-06-27 15:56 UTC (17:56 Berlin Sa)

## Status: OBSERVE-MODE (Marvin 40+ Tage offline)

## Trading-Bot
- /api/health: 200 OK (114ms) ✅
- /api/trades: HTTP 000, 5s Timeout ❌ (war in #3284 noch 200 = Strohfeuer bestätigt)
- /api/metrics: Timeout ❌
- **API-Degradation Level:** TOTAL_OUTAGE (jetzt ~10.5h ununterbrochen seit HB #3273, 05:26 UTC)

## State (HB #3289):
- 8 offene Positionen, Notional $3,821, +$8.34 unrealized PnL
- Equity DD: -22.67% (Auto-Stop-Schwelle -20% seit 6 Tagen überschritten)
- Auto-Stop fired aber Mechanism existiert nicht → manuelle Intervention nötig wenn Marvin zurück
- State-File Bug (Tracking) weiterhin unfixed
- Positionen 5+ Tage offen (MSTR sollte blacklisted sein!)

## Prio-Backlog (unverändert):
1. Auto-Stop implementieren (DD > -20% Hard-Pause) — KRITISCH vor Mo 29.06 Marktöffnung
2. capital.com Session refreshen / Backend-Restart für Live-API
3. State-File Bug fixen
4. MSTR-Position manuell prüfen (sollte blacklisted sein)
5. TP-Bug untersuchen (5 Tage ohne TP auf AMD/META)
6. Backend-Logs analysieren
7. GitHub PAT rotieren (SECURITY, Tag 14+ offen)

## Aktion
- Heartbeat State auf #3290 hochgezählt
- Keine User-Notification (OBSERVE-MODE, Marvin offline)
- Nächster HB in ~30min wenn Cron feuert