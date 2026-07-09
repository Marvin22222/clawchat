# Heartbeat #3222 — 2026-06-25 18:26 UTC (20:26 CEST Berlin)

## Status (vs #3221)
- Bot: **FLAT** (0 offene Positionen) — unverändert
- Balance: **$773.35** (Δ $0.00 vs #3221)
- Equity = Balance (kein uPnL)
- API Health: OK

## Closed Snapshot (rolling)
- 7d: 43 trades | Total: -$92.15 | WR: 37.2% | PF: 0.48 (unverändert)
- 2d: unverändert (kein neuer Trade)
- Letzter Trade: AMZN +$15.55 @ 2026-06-24 15:14:26 UTC (seit #3216)

## All-Time (capital.com metrics)
- 1235 trades, WR: 39.8%, PF: 0.76, totalProfit: -$645.18 (unverändert vs #3221)
- bestTrade: +$27.38 | worstTrade: -$22.50

## Trend seit letztem HB (#3221 → #3222, ~30min)
- Bot weiterhin FLAT seit ~27h12min (kein Signal-Aufkommen, +30min)
- Balance stabil $773.35 (Δ $0.00)
- API alle grün, keine 429, keine Errors
- 7d PF 0.48 unverändert (rot, strukturelles Problem bleibt)
- 24h PF 1.29 weiter kleiner Lichtblick

## Bot-FLAT-Dauer
- Seit: 2026-06-24T15:14:26Z (AMZN Close)
- Dauer: **~27h12min** (vs #3221 26h42min, +30min)
- Trend: Stille Phase setzt sich fort (Marktbedingungen ruhig für den Bot)

## Offene Kritische Punkte (unverändert)
- ⚠️ DD > 20% seit 13+ Tagen ohne Auto-Stop-Mechanismus (Tag 13)
- 🔴 GitHub PAT hardcoded Tag 13+ (nicht rotiert) — KRITISCH
- 🔴 MSTR noch nicht hard-blacklisted (4/4 Loss-Pattern in 7d)
- 🟡 TP-Bug (AMD/META dokumentiert) noch nicht analysiert
- 🟡 META -$8.83 close @ 22.06 dokumentiert (TP-Bug-Pattern #2)

## Aktion
**Keine.** Standing Rules aktiv:
- OBSERVE-MODE (Marvin 40+ Tage offline)
- Berlin Werktag Abend (20:26 CEST) → kein User-Notify
- Keine offenen Positionen, kein Handlungsbedarf
- 7d PF 0.48 weiter rot, 2d PF 1.29 kleiner Lichtblick

## Nächster Check
~30 min (Heartbeat #3223)