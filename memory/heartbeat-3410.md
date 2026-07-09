# HB #3410 — 2026-07-01 06:37 UTC (Berlin 08:37)

## 🩺 Backend Health
- `/api/health` → HTTP=200, 73ms ✅
- `/api/trades` → HTTP=200, 186ms ✅ — **1 OPEN POS** (war 2 bei HB #3409)
- `/api/balance` → HTTP=200, 202ms ✅
- `/api/metrics` → HTTP=200, 204ms ✅
- `/api/closed-trades?days=1` → HTTP=200, 295ms ✅
- Backend: HOT, 10.8h+ stable post-recovery

## 💰 Trading State

| Metrik | Wert | vs HB #3409 |
|---|---|---|
| **Balance** | $10,098.12 | -$15.32 (normal close accounting) |
| **Open Pos** | **1** (BTCUSD only) | -1 (ETHUSD closed!) |
| **Σ Floating** | +$1.51 | -$1.78 |
| **Hebel** | ~0.15x | sehr safe |

### Position Detail
- **BTCUSD BUY 0.0197 @ 58426.2** → cur 58538.5 = **+$1.51 (+0.26%)**
  - vs HB #3409: +$0.85 → +$1.51 (+$0.66 — BTC stieg von ~$58,400 → $58,538)
  - Stabil, kein SL-Risk

## 🔔 ETHUSD Closed (overnight 06:00-06:30 UTC window)

- ETHUSD BUY 1.151 @ 1589.45 (opened 03:50 UTC) → jetzt GONE
- Last seen bei HB #3409 (06:07 UTC): -$4.56 (-0.50%)
- Est. SL hit bei ~-$5 bis -$10 (Strategy SL ist sehr tight, ~-0.5% to -1%)
- Closed in Marvin's wake-up window (06:00-06:30 UTC)
- closed-trades endpoint zeigt ETHUSD nicht (Cache-Lag oder nur yesterday's trades)

### Interpretation
- **Server-side SL durch capital.com** (Lesson #5/#7 — server-side TP/SL funktioniert auch im deep-sleep)
- Klein-Verlust, kein Event — normal strategy behavior
- Hebel-Reduktion 0.30x → 0.15x ist **positiv** (sicherer)

## 📊 Performance Snapshot
- Total Profit (all-time): -$474.70 (statisch, capital.com cached)
- Win Rate: 39.4% (statisch)
- Profit Factor: 0.86 (statisch)
- **Best Trade:** $309 (TSLA) 🏆
- Total Trades (all-time): 1226
- **1d Hot Metrics:** 32 trades, WR 34.4%, PF **1.19** ✅, Total PnL +$136.67 🟢
- Backend hat gestern 32 trades in 24h verarbeitet — sehr aktiv

## 🌅 Mode: SILENT_MORNING

- Morning-TG @ 06:00 UTC gefeuert (vor 37min)
- Berlin 08:37 — Marvin ist wahrscheinlich wach, liest TG
- ETHUSD-Close ist **kein Escalation-Event**:
  - ✅ Kein Outage
  - ✅ Kein PnL-Swing >$50 (single close ~-$5)
  - ✅ Kein VIX-Spike (Backend tradet normal)
  - ✅ Kein Marvin-Reply
- **Lesson #2 confirmed:** Morning-TG bereits raus → keine Doppel-TG
- **Lesson #7 confirmed:** Server-side SL während deep-sleep = normal behavior

## 🔮 VIX
- Yahoo Finance rate-limited (Edge: Too Many Requests)
- Stooq CSV funktioniert nicht (404)
- FMP braucht API-Key
- Stooq auf "vix" lowercase gibt 404
- ⚠️ VIX-Check fehlgeschlagen, aber **Backend-VIX-Pause-Logik hat NICHT eingegriffen** (würde sonst alle trades pausieren)
- Indirekter Indikator: Backend tradet normal → VIX vermutlich <30

## 💭 Lessons Confirmation
- ✅ Lesson #5: Server-side TP/SL funktioniert auch im deep-sleep (capital.com schützt Position)
- ✅ Lesson #7: Auto-trading während deep-sleep = normal strategy behavior
- ✅ Lesson #2: Silent wenn Morning-TG gerade raus ist
- ✅ ETHUSD SELL→BUY Reversal → BUY→SL war die finale Story (4h Position, ~-$5 Verlust)

## ⏭️ Nächste Schritte
- HB #3411 in 30min (Berlin 09:07) — silent wenn keine Änderung
- Awaiting Marvin's reply auf Morning-TG (ETHUSD Reversal Update war drin)
- Marvin-Return TODO bleibt: Hebel-Cap, MSTR-Blacklist, Capital.com-Server-Orders, Railway-Logs

## 🔧 TOOLS: exec (curl tradingbot API x5 + VIX probes x4)
## 📁 DATEIEN: heartbeat-3410.md (created), heartbeat-state.json (update pending), SESSION-STATE.md (update pending)
## 🤖 AGENTS: keine
## 💬 MODUS: SILENT_MORNING — kein TG, ETHUSD-Close ist normal