# Heartbeat #3220 — 2026-06-25 17:26 UTC (19:26 CEST Berlin)

## Status (vs #3219)
- Bot: **FLAT** (0 offene Positionen) — unverändert
- Balance: **$773.35** (Δ $0.00 vs #3219)
- Equity = Balance (kein uPnL)
- API Health: OK

## Closed Snapshot (rolling)

### 2d (rolling) — verbessert seit #3219
- Count: 7 | Total: **+$5.57** | WR: 42.9% (3W/4L) | PF: **1.29** ✅
- Top: AMZN +$15.55, AMD +$7.73, ETHUSD +$1.82
- Flop: MSTR -$10.11, TSLA -$5.04, NVDA -$4.27
- BTCUSD -$0.11 (Mini-Loss)

### 7d (rolling) — unverändert
- Count: 43 | Total: -$92.15 | WR: 37.2% | PF: 0.48
- MSTR weiterhin Verlierer-Top ($-60.09, 4/4 Pattern)

## All-Time (capital.com — 3. Roll-over-Korrektur in Folge!)
- Trades: **1135** (war 1233 → 1254 → 1233 → **1135**, Δ -98) | WR: 39.7% | PF: 0.74 | Total: **-$643.58** (war -$634.92, -$8.66)
- Hinweis: Trade-Count schwankt weiter zwischen Backends. Stale-Data-Roll-over
  oder Duplikat-Korrektur. **3. Korrektur in Folge** — Backend-Datenqualität Thema,
  aber kein Live-Marktereignis.

## Trend seit letztem HB (#3219 → #3220, ~30min)
- Bot weiterhin FLAT (kein neuer Trade in 30min)
- 2d closed PF von 0.95 → 1.29 verbessert (rolling window erweitert sich)
- Balance $0 Delta, Status stabil
- API alle grün, keine 429, keine Errors
- /api/overview Endpoint wieder Timeout (Exit 28 = curl 10s timeout)

## Bot-FLAT-Dauer
- Seit: 2026-06-24T15:14:26Z (AMZN Close)
- Dauer: **~26h12min** (vs #3219 25h42min, +30min)

## Offene Kritische Punkte (unverändert)
- ⚠️ DD > 20% seit 13+ Tagen ohne Auto-Stop-Mechanismus (Tag 13)
- 🔴 GitHub PAT hardcoded Tag 13+ (nicht rotiert) — KRITISCH
- 🔴 MSTR noch nicht hard-blacklisted (4/4 Loss-Pattern in 7d)
- 🟡 TP-Bug (AMD/META dokumentiert, NVDA-Vorstufe) noch nicht analysiert
- 🟡 /api/overview Endpoint weiterhin Timeout (war schon im 06.06.2026 ausgefallen)

## Aktion
**Keine.** Standing Rules aktiv:
- OBSERVE-MODE (Marvin 40+ Tage offline)
- Berlin Werktag Abend (19:26 CEST) → kein User-Notify
- Keine offenen Positionen, kein Handlungsbedarf
- 2d closed PF > 1 ist kleiner Lichtblick, aber strukturell 7d PF 0.48 weiter rot

## Nächster Check
~30 min (Heartbeat #3221)
