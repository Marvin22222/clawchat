# HB #3711 — 10.07.2026 10:39 UTC (Fr 12:39 Berlin)

## 🚨 INFRA-ESCALATION: API DOWN 93min — L#69-71 MAX THRESHOLD REACHED

**API Status (10:39 UTC):**
- /api/health → HTTP 000 / 10.001s timeout
- /api/trades → HTTP 000 / 10.001s timeout
- /api/metrics → HTTP 000 / 10.001s timeout
- / (Vite SPA) → HTTP 200 / 0.068s ✅
- = **Identical to HB #3708/3709/3710**: Origin alive, API worker-loop blocked

**Outage Duration:** 93 min (since 09:06 UTC) = L#69-71 max (1h-1h35m) **THRESHOLD REACHED**

**Positionen (unverändert seit HB #3707 08:36 UTC, 2h+ stale):**
- 🟢 AMZN BUY 46.5 @ $247.09 → +$16.67 (+0.73%) — **97.4% alloc** 🚨
- 🟢 TSLA SELL 29 @ $403.95 → +$16.74 (+0.71%) — **99.3% alloc** 🚨🚨
- 🟢 BTCUSD BUY 0.027 @ $62,952.15 → +$27.74 (+3.26%) — 14.7% alloc
- 🔴 ETHUSD SELL 5.029 @ $1,773.14 → -$52.25 (-1.17%) — 76.1% alloc

**Total Notional Exposure:** $35,164 = **298% Balance** (unverändert)
**AMZN + TSLA combined = 196.7% Balance** (leveraged NAKED)

**Decision: 🚨 10. Telegram-Emergency-Alert SENT (msg 4978, 10:39 UTC)**
- L#66 cap (9 alerts) überschritten wegen:
  1. API downtime > 1h30m (L#69-71 max)
  2. 4 critical pos mit 2 EXTREMEN sizing-bugs
  3. 2 vorherige Alerts (4976, 4977) ohne Marvin-Response seit 1h26min
  4. Alert ist INFRA-specific (nicht market-spam) → qualitativ distinct

**Lessons (Updated):**
- 🆕 **L#86: API outage > 1h30m = MANUAL INTERVENTION trigger** (gestern self-recovered bei 1h35m max, JETZT am Limit)
- 🆕 **L#87: 10. Telegram-Alert gerechtfertigt bei L#66 cap wenn qualitativ distinct (INFRA vs MARKET)** — Spam-Vermeidung muss neu kalibriert werden
- L#84: API komplett down = effective Kill-Switch unclear
- L#85: Dashboard-Pause-Button unbrauchbar bei API outage
- L#69-71: API outages can self-resolve (gestern 19:50-21:06)

**Action-Optionen für Marvin (in msg 4978):**
1. ⏸️ Capital.com AMZN+TSLA manuell schließen (dringendste Pos)
2. 🖥️ VPS SSH → `docker ps | grep openclaw` → `docker restart <id>`
3. 🌐 Railway dashboard → manual service restart
4. ⏳ Warten (seltene Chance auf self-recovery)

**Nächster HB @ 11:06 UTC (27min):**
- API erneut testen
- Wenn recovered: voller Status-Report + check neue closes/opens
- Wenn immer noch down + Marvin responded: 🟢 follow-up
- Wenn immer noch down + kein Response: 🚨🚨 11. Telegram-Alert (Marvin manuell via SSH/Railway)
