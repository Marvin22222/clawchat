# Heartbeat #3389 — 2026-06-30 19:06 UTC (21:06 CEST Berlin)

## 🟢 Backend RECOVERED + stabil, aber /metrics degradiert

**API-Status (19:06 UTC, +28min vs HB #3388 18:38 UTC):**
- `/api/health` → **200 OK 2.07s** ✅ (stabil)
- `/api/trades` → **200 OK ~4s** ✅ — 8 Open Pos
- `/api/balance` → **200 OK** ✅ — **$10,028.59** (+$88.57 in 30min!)
- `/api/metrics` → ⚠️ **TIMEOUT >45s** — degradiert seit Recovery! Andere Endpoints OK
- `/api/closed-trades?days=1` → **200 OK** ✅ — 17 closes +$85.43 (PF 1.14, WR 41.2%)
- Dashboard SPA `/` → **200 OK 76ms** ✅

**Volle Recovery bestätigt (außer /metrics)**, Balance wächst, daily PnL weiter positiv.

## 📊 CURRENT 8 OPEN POSITIONS @ 19:06 UTC

| Symbol | Dir | Entry | Current | PnL | PnL% | Notional | Note |
|---|---|---|---|---|---|---|---|
| META | BUY | 554.44 | 560.82 | **+$99.75** | +4.40% | $10,091 | ↑ von +$88.73 |
| TSLA | BUY | 417.62 | 422.60 | **+$62.81** 🏆 | +1.02% | $6,139 | ↑ von +$12.10 — TSLA läuft! |
| ETHUSD | BUY | 1563.65 | 1577.52 | +$14.18 | +0.73% | $1,950 | ↑ von +$7.07 |
| BTCUSD | BUY | 58426.20 | 58560.05 | +$1.88 | +0.16% | $1,151 | ↑ von -$2.26 |
| NVDA | SELL | 196.84 | 199.03 | -$39.20 | -1.00% | $3,917 | ↓ von -$28.39 |
| AMZN | BUY | 241.09 | 238.03 | -$54.91 | -1.13% | $4,846 | ↑ von -$56.30 (partial recovery) |
| AMD | SELL | 579.05 | 583.37 | **-$90.12** ⚠️ | -0.67% | $13,393 | ↓ von -$68.84 — OUTAGE-OPEN |
| MSTR | BUY | 85.81 | 85.53 | -$32.62 | -0.37% | $8,880 | ↑↑ von -$99.65 — partial recovery — OUTAGE-OPEN |

**Σ Floating -$38.23** (vs -$147.54 bei HB #3388 → +$109 verbessert!)
**Σ Notional $50,368** / Balance $10,028.59 = **5.02x Hebel** ⚠️ (vs 5.07x)

## 🏆 Daily Standings 17 closes

| | Trades | PnL |
|---|---|---|
| **TSLA** | 2 (1 closed +$309, 1 OPEN +$62.81) | **+$383.52** 🔥 |
| NVDA | 2 | +$59.96 |
| AMD | 1 | +$39.64 |
| META | 2 | +$39.39 |
| BTCUSD | 2 | -$24.87 |
| AAPL | 2 | -$35.07 |
| ETHUSD | 1 | -$103.86 |
| **MSTR** | 3 | **-$210.47** ⚠️ |
| Σ | 17 | **+$85.43** (PF 1.14, WR 41.2%) |

## ⚠️ KONSTANTE TRIGGER-BEDINGUNGEN

### 1. Leverage 5.02x — STILL ÜBER TRIGGER
- 5x Telegram-Trigger bleibt aktiv, Schwelle nur marginal unterschritten
- Treiber weiterhin: 2 Outage-Pos MSTR $8.881 + AMD $13.393 = ~50% des Notional-Risikos
- Worst-Case bei -10% Market-Move: -$5,037 unrealized = -50% DD vom Start

### 2. /metrics Endpoint degradiert
- HB #3388: 9.5s ok → jetzt TIMEOUT >45s
- Andere 5 Endpoints ok → 1 Endpoint blockiert
- Vermutlich capital.com-Counter-Reaggregation-Query blockiert Backend-Single-Thread
- Workaround: Metrics nicht zwingend jeden HB nötig

### 3. MSTR Frage weiter offen
- Tag-total MSTR -$243 (3 closed -$210 + offene -$33)
- Vorher: gestern -$310, jetzt -$243 — partial recovery
- BUT: MSTR war gestern schon Worst-Performer (-7.36%) und vorgestern auch
- Blacklist-Empfehlung steht weiter — User-Entscheidung

### 4. Capital.com Entries-während-Outage Frage
- 2 Pos (MSTR BUY 17:15, AMD SELL 17:30) während 3h Backend-Down eröffnet
- Wenn capital.com server-side Auto-Trading macht → kritische Sicherheits-Frage
- Workaround-Hypothese: capital.com lokal laufender Algo ODER Order-Tickets queued

## 📈 Verlauf Trend

| Time | Balance | Float | Lev | Notes |
|---|---|---|---|---|
| HB #3376 12:35 | $9,866.25 | -$130.66 | 3.6x | Recovery nach 21h Down (gestern) |
| HB #3377 13:05 | $9,861.93 | -$27.32 | 2.71x | BTCUSD close -$120.64 (server-side SL!) |
| HB #3379 14:06 | $9,974.47 | +$239.47 | 3.66x | TSLA Flip WIN +$229 |
| HB #3388 18:38 | $9,940.02 | -$147.54 | 5.07x | Backend recovered, 5x trigger |
| **HB #3389 19:06** | **$10,028.59** | **-$38.23** | **5.02x** | TSLA rally, floating erholt sich |

→ Trend positiv: Balance +$162 in 7h, Floating +$109 in 30min
→ Daily PnL von -$260 gestern → +$85 heute = **+$345 SWING POSITIV**

## 🎯 Bei Marvin-Rückkehr zu klären (3 Prio-1 Fragen)

1. **Hebel 5x-Reduzierung nötig?** Aktuelle 5.02x = ~50% aus MSTR+AMD Outage-Pos
2. **MSTR Blacklist bestätigen?** Tag-3 in Folge Worst-Performer, heute -$243
3. **Capital.com Entries-während-Outage Mechanismus?** Server-side Auto-Trading?

## Lessons Confirmation

- ✅ TSLA Direction-Flip war richtig (+$383.52 Tag-Total, +$62.81 offen)
- ✅ capital.com server-side TP/SL funktioniert auch nach Recovery weiterhin
- ⚠️ /metrics-Endpoint kann nach Backend-Down degradiert sein (Backend-Recovery nicht symmetrisch)
- ⚠️ 5x Leverage-Trigger persistent seit HB #3388 — Telegram-Notify-Threshold überschritten
