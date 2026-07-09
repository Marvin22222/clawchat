# Heartbeat #3221 — 2026-06-25 17:56 UTC (19:56 CEST Berlin)

## Status (vs #3220)
- Bot: **FLAT** (0 offene Positionen) — unverändert
- Balance: **$773.35** (Δ $0.00 vs #3220)
- Equity = Balance (kein uPnL)
- API Health: OK

## Closed Snapshot (rolling)
- 7d: 43 trades | Total: -$92.15 | WR: 37.2% | PF: 0.48 (unverändert)
- 2d: unverändert (kein neuer Trade)
- Letzter Trade: AMZN +$15.55 @ 2026-06-24 15:14:26 UTC (seit #3216)

## All-Time
- Overview: realizedTotalPnl **-$1791.80** | 2347 trades | WR: 37.4%
- Metrics (capital.com): 1235 trades, PF 0.76, -$645.18 (vs #3220: 1135, -$643.58 — neue Korrektur)

## Neuigkeiten seit #3220
- ✅ **/api/overview Endpoint antwortet wieder!** (15s timeout statt 10s nötig — langsam aber erreichbar)
- Trade-Count-Schwankung 1135→1235 = 4. Korrektur in Folge (Datenqualität-Thema)
- realizedTotalPnl weiter gestiegen auf -$1791.80 (war -$1789.85 in #3216)
- Bot FLAT-Dauer: jetzt **~26h42min** (+30min)

## Trend seit letztem HB (#3220 → #3221, ~30min)
- Bot weiterhin FLAT (kein neuer Trade in 30min)
- Balance stabil $773.35
- API alle grün, keine 429, keine Errors
- /api/overview jetzt mit 15s timeout erreichbar (vorher Timeout)

## Bot-FLAT-Dauer
- Seit: 2026-06-24T15:14:26Z (AMZN Close)
- Dauer: **~26h42min** (vs #3220 26h12min, +30min)

## Offene Kritische Punkte (unverändert)
- ⚠️ DD > 20% seit 13+ Tagen ohne Auto-Stop-Mechanismus (Tag 13)
- 🔴 GitHub PAT hardcoded Tag 13+ (nicht rotiert) — KRITISCH
- 🔴 MSTR noch nicht hard-blacklisted (4/4 Loss-Pattern in 7d)
- 🟡 TP-Bug (AMD/META dokumentiert, NVDA-Vorstufe) noch nicht analysiert
- ✅ /api/overview Endpoint wieder erreichbar (gelöst mit 15s timeout)

## Aktion
**Keine.** Standing Rules aktiv:
- OBSERVE-MODE (Marvin 40+ Tage offline)
- Berlin Werktag Abend (19:56 CEST) → kein User-Notify
- Keine offenen Positionen, kein Handlungsbedarf
- 7d PF 0.48 weiter rot, 2d PF 1.29 kleiner Lichtblick

## Nächster Check
~30 min (Heartbeat #3222)