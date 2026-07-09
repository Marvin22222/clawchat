# Heartbeat #3209 — 2026-06-25 10:26 UTC (12:26 CEST)

## Status-Snapshot
- **API Health:** OK ✅
- **Balance:** $773.35 (unverändert seit HB#3203)
- **Open Positions:** 0 (FLAT)
- **Bot Flat Duration:** ~19h12min (seit 2026-06-24 15:14 UTC)
- **Drawdown:** -22.67% (> 20% Schwelle seit 13+ Tagen)

## Trend seit HB#3208 (26min)
- Keine neuen Trade-Events
- Balance unverändert ($773.35)
- API stabil, alle Endpoints liefern Daten (overview endpoint leerer Body)
- Equity = Balance = $773.35 (kein uPnL)

## 24h Metriken (Closed, unverändert)
- Count: 3 | Total: +$17.26 | WR: 66.7% | PF: 157.91
- Letzter Trade: AMZN +$15.55 um 2026-06-24 15:14 UTC

## 7d Metriken (Closed, Window-Roll Shift)
- **NEU:** Count: 43 | Total: -$92.15 | WR: 37.2% | PF: 0.48 | avgWin $5.22 | avgLoss -$6.51 | best $17.09 | worst -$22.50
- (Vorher HB#3208: 44 / -$78.07 / WR 38.6% / PF 0.56 → Window hat sich leicht verschoben, ein Trade rausgefallen, kumulativ negativer)

## All-Time (capital.com Scope)
- Trades: 1256 | WR: 39.3% | PF: 0.73 | Total: -$734.45
- (refresh-Artefakt: weiterhin kleine Differenzen ohne neue Trade-Events)

## Offene Kritische Punkte (unverändert)
- ⚠️ DD > 20% seit 13+ Tagen ohne Auto-Stop-Mechanismus
- 🔴 GitHub PAT hardcoded Tag 13 (nicht rotiert)
- 🔴 MSTR noch nicht hard-blacklisted (4/4 Loss-Pattern in 7d)
- 🟡 TP-Bug (AMD/META dokumentiert, NVDA-Vorstufe) noch nicht analysiert

## Aktion
**Keine.** Standing Rules: kein Notify in OBSERVE-MODE (Marvin 40+ Tage offline, Berlin Werktag Mittag).

## Nächster Check
~30 min (Heartbeat #3210)