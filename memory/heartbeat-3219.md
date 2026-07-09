# Heartbeat #3219 — 2026-06-25 16:56 UTC (18:56 CEST Berlin)

## Status (vs #3218)
- Bot: **FLAT** (0 offene Positionen) — unverändert
- Balance: **$773.35** (Δ $0.00 vs #3218)
- Equity = Balance (kein uPnL)
- API Health: OK (alle Endpoints liefern Daten)

## 24h Closed (rolling)
- Count: 1 | Total: +$15.55 | WR: 100% | PF: 15.55
- AMZN +$15.55 @ 2026-06-24 15:14:26 UTC (unverändert seit #3216)

## 7d Closed (rolling, unverändert)
- Count: 43 | Total: -$92.15 | WR: 37.2% | PF: 0.48
- MSTR weiterhin Verlierer-Top ($-60.09)

## All-Time (capital.com — Korrektur #3216)
- Trades: **1233** (war 1254, -21) | WR: 39.8% | PF: 0.76 | Total: **-$634.92** (war -$623.46, -$11.46)
- DD: -22.67% (unverändert)
- Hinweis: Trade-Count und Total haben sich erneut verschoben — vermutlich Stale-Daten Roll-over
  oder Duplikat-Korrektur im Backend. Kein neues Marktereignis.

## Trend seit letztem HB (#3218 → #3219)
- Keine neuen Trade-Events
- Bot weiterhin FLAT — kein Signal-Aufkommen
- API stabil
- Marktbedingungen ruhig

## Offene Kritische Punkte (unverändert)
- ⚠️ DD > 20% seit 13+ Tagen ohne Auto-Stop-Mechanismus
- 🔴 GitHub PAT hardcoded Tag 13+ (nicht rotiert) — KRITISCH
- 🔴 MSTR noch nicht hard-blacklisted (4/4 Loss-Pattern in 7d)
- 🟡 TP-Bug (AMD/META dokumentiert, NVDA-Vorstufe) noch nicht analysiert

## Aktion
**Keine.** Standing Rules aktiv:
- OBSERVE-MODE (Marvin 40+ Tage offline)
- Berlin Werktag Nachmittag (18:56 CEST) → kein User-Notify
- Keine offenen Positionen, kein Handlungsbedarf

## Nächster Check
~30 min (Heartbeat #3220)