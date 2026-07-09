# Heartbeat #3207 — 2026-06-25 09:56 UTC (Berlin 11:56)

## Modus
**OBSERVE-MODE** — Marvin 40+ Tage offline + Berlin Werktag Vormittag.

## Trading Bot Status (API-Truth)
- **Balance:** $773.35 (Δ 0.00 seit HB#3206)
- **Drawdown:** -22.67% (Tag 13, unverändert)
- **Open Positions:** 0
- **Bot FLAT seit:** 2026-06-24 15:14:26 UTC (~18h42min, +30min)
- **API Health:** OK

## 24h Metriken (Closed, unverändert)
- Count: 3 | Total: +$17.26 | WR: 66.7% | PF: 157.91
- Letzter Trade: AMZN +$15.55 um 2026-06-24 15:14 UTC

## 7d Metriken (Closed, unverändert)
- Count: 44 | Total: -$78.07 | WR: 38.6% | PF: 0.56

## All-Time (capital.com Scope, refresh)
- Trades: 1257 | WR: 39.4% | PF: 0.73 | Total: -$734.15
- Winning: 495 | Losing: 757 | Best: +$27.38 | Worst: -$22.50
- (HB#3206 hatte 1263 trades/-$734.35 → Differenz -6 trades/+$0.20, kein neues Trade-Event → Scope/Refresh-Artefakt)

## Trend seit HB#3206 (30min)
- Keine neuen Trade-Events
- Bot ruht weiter auf DD-Floor — keine Exposure
- API-Endpoints stabil
- Equity = Balance = $773.35 (kein uPnL)

## Offene Kritische Punkte (unverändert)
- ⚠️ DD > 20% seit 13+ Tagen ohne Auto-Stop-Mechanismus
- 🔴 GitHub PAT hardcoded Tag 13 (nicht rotiert)
- 🔴 MSTR noch nicht hard-blacklisted (4/4 Loss-Pattern in 7d)
- 🟡 TP-Bug (AMD/META dokumentiert, NVDA-Vorstufe) noch nicht analysiert

## Aktion
**Keine.** Standing Rules: kein Notify in OBSERVE-MODE (Marvin 40+ Tage offline, Berlin Werktag Vormittag).

## Nächster Check
~30 min (Heartbeat #3208)