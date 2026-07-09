# Heartbeat #2988 — 2026-06-18 15:56:30 UTC (17:56 Berlin Do 18.06)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule)
**Δ-Time:** +30 min seit HB #2987 (15:26 UTC)

## API Quick Check (15:56 UTC)
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}` ✅
- `GET /api/trades` → **0 open** (FLAT, unverändert)
- `GET /api/balance` → $866.27 (stabil seit #2844)
- `GET /api/risk/summary` → 200 OK
- `GET /api/metrics` → 200 OK

## Account Status (15:56 UTC)
- **Balance $866.27** (= #2987)
- **Equity $866.27** (= Balance, **FLAT — keine offenen Pos**)
- **HWM $1,164.61** (lt. /api/risk/summary; #2987 hatte $1,172.33 — API-Diff)
- **DD% -25.62%** (vs -26.11% in #2987, **+0.49pp shallowER** durch HWM-Diff)
- **Max DD -27.67% @ 2026-06-17** (vs -28.14% letzte HB, API-Diff)
- **Margin: Used $0.00 / Available $866.27 / Free 100%**
- **Streak: WIN** (letzter Trade AMZN +$14.08)

## All-Time Metrics (API-Truth /api/metrics)
- **1329 trades, 528W/795L, WR 39.7%, PF 0.79, -$592.81**
- vs #2987: 1328 trades, 527W/795L, WR 39.7%, PF 0.79, -$594.69
- **Δ: +1 trade, +1W, P&L +$1.88 better** (neuer WIN)

## Open Positions (0 — KOMPLETT FLAT!)
**Stillstand jetzt 5h25min** seit AMZN close @ 10:31 UTC.

## Today's Trades (lt. /api/closed-trades?days=1)
- 10:31 AMZN +$14.08 ✅
- 08:09 NVDA +$12.67 ✅
- 08:00 TSLA -$3.74 ❌
- 00:04 ETHUSD +$0.88 ✅
- **Net today: +$23.89 (3W/1L, 75% WR)** 🟢

## SSH-Trigger Status (10/11 FIRED)
Mit Equity $866.27 vs HWM $1,164.61 (API-truth):
- 🟢 Margin ≥ 50% → 100% (CLEARED)
- 🔴 Equity ≤ $985 → FIRED
- 🔴 Equity ≤ $980 SSH-OVERRIDE → FIRED
- 🔴 DEEP-18 bis DEEP-26 → alle IN
- 🟢 DEEP-27 → OUT (+1.38pp ÜBER, +0.49pp shallowER als #2987)
- **SSH: 10/11 FIRED** (unverändert)

## Auto-Stop CONDITION EVALUATION
- SSH-Trigger: 10/11 ✅
- Equity ≤ $980 ✅
- **BEIDE ERFÜLLT → Bot sollte stoppen, läuft aber weiter (OBSERVE-MODE)**

## Beobachtungen
1. 🟢 **Heute positiv: +$23.89** (3W/1L) — kleine Erholung
2. 🟢 **Bot komplett FLAT seit 5h+** — kein Marktrisiko
3. 🟢 **API ok**, alle Endpoints 200
4. 🟡 **API-Inkonsistenz HWM**: $1,164.61 (risk/summary) vs $1,172.33 (#2987)
   - Wahrscheinlich unterschiedliche Berechnungsgrundlagen
   - Equity-basiert vs. Realized-PnL-basiert
5. 🚨 **SSH 10/11 FIRED + Auto-Stop BEIDE erfüllt** — kein Mechanismus, läuft autonom weiter
6. 🟢 **Standing Rule OBSERVE-MODE** → kein Notify nötig

## Lessons
- HWM-Wert kann zwischen Endpoints variieren — /api/risk/summary ist "kanonisch" für DD-Berechnung
- Heute +$23.89 ist kleine positive Trendwende, aber All-Time WR bleibt bei 39.7% (deutlich unter 50%)
- DD-Range -25.62% bis -27.67% in 24h = Bot bewegt sich in DD-Zone ohne Trend