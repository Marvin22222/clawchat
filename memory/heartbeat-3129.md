# Heartbeat #3129 — 2026-06-23 08:26 UTC (10:26 Berlin)

**TRADING-BOT STATUS (API-Truth, +1h seit #3128):**

**BALANCE & PnL:**
- Balance: **$822.62** (vs Start $1000 = **-17.74%**) — DOWN $35.12 seit #3128 ($857.74)
- Open Positions: **4** (war 6 → 5 → 4; 2 closes im Fenster)
- Realized (all-time): **-$584.78** (war -$538.28, -$46.50 schlechter)
- 7d realized: **-$151.71**, WR **38.2%**, PF **0.44** ⚠️ (deutlich schlechter als all-time)
- All-time: **1289 trades**, WR **39.7%**, PF **0.79**

**CLOSES IM FENSTER (07:26 → 08:26 UTC):**
- 08:00 batch (SSH-triggered, 3 simultan):
  - TSLA BUY: **-$22.50** 🔴 (matched worstTrade!)
  - NVDA BUY: **-$17.38** 🔴
  - AMZN BUY: **-$7.54** 🔴
  - Batch-Sum: **-$47.42**
- 08:17 ETHUSD SELL: **+$11.44** ✅ (winner nach 16h+)
- Net 1h: **-$35.98** über 4 closes

**AKTUELLE OFFENE POSITIONEN (4, ALLE SELL!):**
1. **META SELL** @572.46 → 559.88, **+$12.54 (+9.20%)** ⭐ TOP (alt, 18h 49min)
2. **MSTR SELL** @106.55 → 105.22, **+$4.63 (+4.98%)** ✅ NEU 08:08
3. **AMZN SELL** @230.45 → 231.22, **-$1.95 (-1.92%)** 🆕 NEU 08:15 (rot, Wiedereinstieg nach 08:00 SL)
4. **AAPL SELL** @294.95 → 295.05, **-$0.56 (-0.40%)** 🆕 NEU 08:08 (leicht rot)

**BEobachtungen:**
- Bot dreht auf Short-Bias: alle 3 neuen Entries sind SELL
- META hält sich stark (+9.2%), größter Winner aktuell
- TSLA -$22.50 ist nun == worstTrade (vorher auch -22.50)
- 7d PF 0.44 vs all-time 0.79 — letzter Tag deutlich schlechter
- Keine 429-Errors, kein VIX-Spike, Health OK
- SSH-Trigger-Pattern bestätigt: 08:00 batch close war SSH-getrieben

**VERDICT: OBSERVE-MODE, kein User-Notify**
- Alles im bekannten Muster (SL-Hits, gelegentliche Winners)
- Keine neuen Anomalien, keine Errors
- 10:26 Berlin = Marvin evtl. wach, aber Strategie-Diskussion nicht durch neuen Trigger gerechtfertigt
- Nächster HB in ~30min