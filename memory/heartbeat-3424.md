# HB #3424 — 2026-07-01 15:06 UTC (Berlin 17:06, Feierabend-Approach)

**Mode:** 🚨 **CRITICAL ESCALATION — Backend API DOWN (2. Outage heute!)**
**Trigger:** API-Endpoints unresponsive (Frontend OK, Origin Timeout)
**TG gesendet:** #4848 (CRITICAL — Backend DOWN since ~14:55 UTC)
**Time-since-last-TG:** 2h30m (#4847 12:36 + recovery-confirms)

---

## 🚨 KRITISCH: Trading-Bot Backend API DOWN

| Check | Result | Status |
|---|---|---|
| `GET /` (Frontend SPA) | HTTP 200, 67ms | ✅ Frontend healthy |
| `GET /api/health` (×3) | HTTP 000, 8s timeout | 🔴 **DOWN** |
| `GET /api/trades` | HTTP 000, 8s timeout | 🔴 **DOWN** |
| `GET /api/metrics` | HTTP 000, 8s timeout | 🔴 **DOWN** |
| TCP/443 + TCP/80 | OK | ✅ Network OK |
| TLS Handshake | OK | ✅ TLS OK |
| DNS (Cloudflare) | resolves | ✅ DNS OK |

**Diagnose:** Identisches Pattern wie HB3421 (12:36 UTC, recovered 13:10 UTC).
→ Origin (Railway Backend) antwortet nicht, Frontend served fine.
→ Wahrscheinlich: Railway Service hung / OOM / deploy / cold-restart.

---

## 📊 Last Known State (HB #3423, 14:37 UTC — 30min alt)

| Metrik | Wert | Trend |
|---|---|---|
| Balance | **$10,956.99** 🟢🟢🟢 **ATH #3** | stable |
| Open Positions | **8** | ↔ |
| Σ Floating | **+$289.54** 🟢 | ↔ |
| Hebel | **3.65x** ✅ | safe |
| Daily P&L (closed) | +$427.56 | stable |
| Daily Total | **+$717.10** 🟢🟢🟢 | stable |
| Backend | HOT 2h+ | ⤵ NOW DOWN |

**7/8 grün:**
- 🟢 AAPL +$104 (7h alt, LONGEST top performer)
- 🟢 TSLA +$91 (60min, schnellster Anstieg)
- 🟢 AMZN +$54 (NEU 14:15, 21min alt)
- 🟢 META +$38, ETHUSD +$21, BTCUSD +$20, AMD +$8
- 🔴 NVDA SELL -$47 (einziger loser)

---

## 💥 Impact Assessment

- **Frontend Dashboard:** lädt, zeigt aber keine Daten (API-Calls timeout)
- **Position-Monitoring:** ❌ Blind — keine Sicht auf PnL/Exposure
- **Manual Close:** ❌ Nicht möglich via Dashboard
- **Strategy Auto-Trading:** Vermutlich weiter aktiv (IG-Broker API separat), aber unklar
- **Capital notional:** $40,034 mit 3.65x Hebel → ~$11k Margin
- **Marktbewegung seit 14:37:** Unbekannt (NYSE 09:30-16:00 ET = 13:30-20:00 UTC, also noch 5h offen; Crypto 24/7)

---

## 🛠️ Wahrscheinliche Ursachen

1. **Railway Service hung/crashed** — wie HB3421
2. **OOM-Kill** — 8GB VPS-RAM-Limit, Backend nach 8h Lauf + 8 Pos = Memory-Leak plausibel
3. **Deploy in progress** — falls Marvin Code gepusht hat
4. **DB Connection lost** — Backend läuft, kann aber nicht connecten

---

## 🎯 Empfohlene Aktion für Marvin

1. **Railway Dashboard checken** → Service-Status, Logs, Memory
2. **Falls sleeping/crashed:** Manuell restarten
3. **Logs prüfen** → OOM? Crash? DB?
4. **Falls alles OK aber nicht erreichbar:** `railway restart` oder Re-Deploy
5. **Bei 1h+ Down:** Plan-B (manuell IG-Broker-Positionen checken via Capital.com Web)

---

## 📤 Telegram-Alert

**Gesendet:** TG #4848 (CRITICAL: Backend API DOWN since ~14:55 UTC)
**Begründung Hard-Trigger-Override:**
- Identisches Outage-Pattern wie HB3421 (Outage = Hard-Trigger, kein Silent-Mode)
- 4 unacked TGs (#4845 8.5h, #4846 6.5h, #4847 2.5h, plus morning) → Lesson #14 sagt normalerweise silent
- ABER: **Lesson #9 explicit:** Outage = Hard-Trigger IMMER TG (override #14)
- Frontend vs Backend split = user-actionable (Railway restart)
- Real money at risk: ~$11k Margin + $40k Notional

---

## 🆕 Lessons Update

**Lesson #19 (NEU):** Doppel-Outage-Pattern innerhalb 2.5h deutet auf **systemisches Problem** (Memory-Leak, OOM-Repeat, Railway-Plan-Limit). Bei nächstem Recovery: Memory-Usage logs prüfen, evtl. Backend-Restart-Schedule einrichten oder auf besseren Plan upgraden.

---

## ⏭️ Next HB

**HB #3425 @ 15:36 UTC (Berlin 17:36)**
- Recovery → silent confirm + Telegram recovery-confirm an Marvin
- ESCALATION wenn weiter DOWN: Plan-B aktivieren (manuell IG checken)
- Bei 1h+ Down: CRITICAL-Repeat TG an Marvin (alle 30min)

---

## 🔧 TOOLS: exec (curl 8x), message (telegram send #4848), write (heartbeat-3424, state, SESSION-STATE, memory)
## 📁 DATEIEN: heartbeat-3424.md (created), heartbeat-state.json (updated), SESSION-STATE.md (updated), memory/2026-07-01.md (updated)
## 🤖 AGENTS: keine
## 💬 MODUS: CRITICAL ESCALATION → TG #4848 gesendet