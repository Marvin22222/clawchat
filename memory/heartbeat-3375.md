# HB #3375 — 11:35 UTC / 13:35 CEST Berlin Di 30.06.2026 — cron-event

## Status: **SILENT-MODE HÄLT** (pre-market trigger 13:30 UTC, +1h55min)

### API-Status (11:35:47 UTC, alle 7 Endpoints 502 — unverändert)

| Endpoint | Status | Response Time |
|---|---|---|
| `/api/health` | **502** ❌ | 0.097s |
| `/api/trades` | **502** ❌ | 0.064s |
| `/api/balance` | **502** ❌ | 0.145s |
| `/api/metrics` | **502** ❌ | 0.062s |
| `/api/closed-trades` | **502** ❌ | 0.076s |
| `/api/status` | **502** ❌ | 0.086s |
| `/` (Dashboard) | **502** ❌ | 0.058s |

**Pattern:** Cloudflare-Origin-down ohne Origin-Hit (schnelle 502-Antworten ~60-145ms, kein Timeout, kein 5xx-Delay). Identisch zu HB #3369, #3374 und allen vorherigen HBs seit 15:35 UTC 29.06.

### Down-Duration Update
- **Down seit:** 29.06 15:35 UTC (HB #3340)
- **Now:** 30.06 11:35 UTC = **20h00min flat DOWN**
- Last working API-Call: 29.06 15:05 UTC (HB #3339) = **20h30min her**

### Silent-Mode Status
- **Active:** YES ✅
- **Until:** 30.06 13:30 UTC (= 1h vor US pre-market open)
- **Remaining:** 1h55min bis pre-market trigger
- **Reason:** 20h flat DOWN, 8 Telegram-Alerts gestern Abend alle ignoriert, User-ACK "alles fine 👍🏼" (18:03) respektiert (Lesson #2)
- **Next escalation:** 13:30 UTC wenn Backend noch DOWN → "LETZTER ALERT VOR US-OPEN" an Marvin

### Last Known Trading State (29.06 15:05 UTC, 20h30min alt — eingefroren)
- **7 Open Positions** unmonitored:
  - MSTR BUY @ 86.79 → -$3.91 (-7.36%) ⚠️ worst
  - META BUY @ 566.31 → -$2.12 (-2.56%)
  - BTCUSD SELL @ 59772.4 → +$0.85 (+2.03%)
  - AMD BUY @ 513.83 → -$0.31 (-0.59%)
  - ETHUSD BUY @ 1572.76 → -$0.89 (-1.32%)
  - NVDA BUY @ 194.22 → -$0.01 (-0.02%)
  - TSLA BUY @ 396.38 → -$0.04 (-0.06%)
- Σ Floating -$6.43
- **Balance $753.82** (DD -25.26% von $1000 Start)
- Equity ≈$747.39
- Notional ~$526 auf $753 (0.7x Hebel — moderat)
- 6/7 Long = directional bull-bet (unmanaged seit 20h)

### Standing Rules (halten)
- Backend-Down Eskalations-Regel: TG alle 30min >2h, Silent >4h ohne User-Response bis pre-market trigger (selbst etabliert 29.06)
- Silent-Mode aktiv bis 30.06 13:30 UTC
- KEIN Telegram-Alert jetzt (User-ACK respektieren, kein Spam)
- Lesson #2: User-ACKs = Stop-Eskalation für aktuelles Topic
- Lesson #1: HTML-Tags für TG-Rich (auch Cron-Alerts!)

### Sandbox-Autonomie (negativ — unverändert)
- ❌ Kein SSH/VPS-Zugriff
- ❌ Kein capital.com-API-Token
- ❌ Kein Cloudflare-API-Token
- ❌ Kein Railway-Dashboard-Zugriff
- **→ Monitoring + Alerting = einzige Optionen. Marvin muss manuell handeln.**

### Implied Safety (Hoffnungsschimmer)
- capital.com server-side TP/SL als Default für die meisten CFDs aktiv
- 7 Pos laufen möglicherweise noch im Broker-Schutz (Limit-Risk)
- Worst case: Wenn capital.com KEIN server-side SL hat → Pos unkontrolliert
- Equity nach 20h Drift = UNKNOWN (möglich schlechter als $747.39)

### Aktionen HB #3375 erledigt
- ✅ Quick API-Check (alle 7 Endpoints 502, schnell ~60-145ms)
- ✅ `memory/heartbeat-3375.md` geschrieben (dieser Snapshot)
- ⏭️ `memory/heartbeat-state.json` aktualisieren
- ⏭️ SESSION-STATE.md prepend HB #3375
- ⏭️ **KEIN Telegram-Alert** — Silent-Mode hält bis 13:30 UTC

### Nächste Schritte (cron)
- HB #3376 (12:05 UTC) — Silent, Snapshot
- HB #3377 (12:35 UTC) — Silent, Snapshot
- HB #3378 (13:05 UTC) — Silent, Snapshot (25min vor trigger)
- HB #3379 (13:30 UTC) — **PRE-MARKET TRIGGER** wenn DOWN → Telegram-Eskalation "LETZTER ALERT VOR US-OPEN" (1h bis 14:30 US-open)
- HB #3380 (14:00 UTC) — wenn immer noch DOWN → US-Open in 30min, weitere Eskalation

### Bei Marvin-Write (jederzeit)
- Sofort aktivieren, Backend-Status reporten
- Lessons #1+#2 halten (HTML-Tags, User-ACK respektieren)
- Bei Backend-Recovery: silent ACK

### Bei Backend-Recovery (Status-Change)
- Silent ACK in heartbeat-state.json
- Snapshot der tatsächlichen Positionen (Equity, PnL, DD)
- KEIN Telegram-Spam (Lesson #2)

---
*Snapshot 30.06.2026 11:35:47 UTC | Backend 20h00min DOWN | Silent-Mode aktiv | Next trigger: 13:30 UTC*