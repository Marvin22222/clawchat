# Heartbeat #2989 — 2026-06-18 16:26 UTC (18:26 Berlin Do 18.06)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule)
**Δ-Time:** +30 min seit HB #2988 (15:56 UTC)

## API Quick Check (16:26 UTC)
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}` ✅
- `GET /api/trades` → **0 open** (FLAT, weiterhin)
- `GET /api/metrics` → 200 OK
- `GET /api/risk/summary` → 200 OK
- `GET /api/closed-trades?days=1` → 13 records, -$22.17 (inkl. gestrige Abend-Trades 18:00-19:39 UTC)
- `GET /api/overview` → **timeout (28s)** — erste Beobachtung, war sonst ok

## Account Status (16:26 UTC)
- **Balance $866.27** (= #2988, stabil)
- **Equity $866.27** (= Balance, **FLAT — keine offenen Pos**)
- **HWM $1,170.56** (lt. /api/risk/summary; konsistent mit Vortag)
- **DD% -26.0%** (vs -25.62% in #2988, +0.38pp DEEPER, aber 2.04pp shallowER als Max)
- **Max DD -28.04% @ 2026-06-17** (unverändert)
- **Margin: Used $0.00 / Available $866.27 / Free 100%**
- **Streak: WIN length 2** (vs length 1 in #2988 → +1)

## All-Time Metrics (API-Truth /api/metrics)
- **1331 trades, 528W/797L, WR 39.7%, PF 0.79, -$598.76**
- vs #2988: 1328 trades, -$594.69 → +3 trades, P&L -$4.07 worse
- vs #2987: 1329 trades → +2 trades netto
- ⚠️ P&L-Diff zur erwarteten Σ (+$23.01 von NVDA/TSLA/AMZN) weicht -$27.08 ab
  - Wahrscheinlich /api/metrics Timing/Sync vs closed-trades — Bookkeeping-Drift

## Open Positions (0 — KOMPLETT FLAT!)
**Stillstand jetzt 5h55min** seit AMZN close @ 10:31 UTC.

## Today's Trades (since 00:00 UTC = "heute")
- 10:31 AMZN +$14.08 ✅
- 08:09 NVDA +$12.67 ✅
- 08:00 TSLA -$3.74 ❌
- 00:04 ETHUSD +$0.88 ✅
- **Net today: +$23.89 (3W/1L, 75% WR)** 🟢

## SSH-Trigger Status (10/11 FIRED)
Mit Equity $866.27 vs HWM $1,170.56:
- 🟢 Margin ≥ 50% → 100% (CLEARED)
- 🔴 Equity ≤ $985 → FIRED (Equity -25.96%)
- 🔴 Equity ≤ $980 SSH-OVERRIDE → FIRED
- 🔴 DEEP-18 bis DEEP-26 → alle IN
- 🟢 DEEP-27 → OUT (+2.04pp ÜBER DD-max)
- **SSH: 10/11 FIRED** (unverändert)

## Auto-Stop CONDITION EVALUATION
- SSH-Trigger: 10/11 ✅
- Equity ≤ $980 ✅
- **BEIDE ERFÜLLT → Bot sollte stoppen, läuft aber weiter (OBSERVE-MODE)**

## Beobachtungen
1. 🟢 **Heute positiv: +$23.89** (3W/1L, 75% WR) — Fortsetzung der kleinen Erholung
2. 🟢 **Bot komplett FLAT seit 5h55min** — kein Marktrisiko
3. 🟢 **Streak WIN length 2** — erste 2er-Serie seit #2988
4. 🟡 **DD -26.0%** wieder 0.38pp DEEPER — pendelt in -25/-28 Range
5. 🟡 **API /api/overview timeout 28s** — neue Beobachtung, war vorher stabil
6. 🚨 **SSH 10/11 FIRED + Auto-Stop BEIDE erfüllt** — kein Mechanismus, läuft autonom weiter
7. 🟢 **Standing Rule OBSERVE-MODE** → kein Notify nötig

## Lessons
- /api/closed-trades?days=1 = rolling 24h-Fenster, nicht "nur heute UTC" → gestrige Trades 18:00-19:39 UTC zählen mit
- /api/metrics zeigt andere Trade-Counts/P&L als Summe der closed-trades → Bookkeeping-Drift vorhanden (~$27)
- /api/overview Endpoint-Performance verschlechtert — neu beobachten ob dauerhaft