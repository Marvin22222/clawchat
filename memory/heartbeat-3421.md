# HB #3421 — 2026-07-01 12:36 UTC (Berlin 14:36, Mittagspause)

**Mode:** 🚨 **CRITICAL ESCALATION — Backend API DOWN**
**Trigger:** API-Endpoints unresponsive (Frontend OK, Origin Timeout)
**Time-since-last-TG:** 3h30m (TG #4846 @ 09:06 UTC) — NEUER Type, gerechtfertigt

---

## 🚨 KRITISCH: Trading-Bot Backend API DOWN

| Check | Result | Status |
|---|---|---|
| `GET /` (Frontend SPA) | HTTP 200, 71ms | ✅ Frontend healthy |
| `GET /api/health` | HTTP 000, 30s timeout | 🔴 **DOWN** |
| `GET /api/trades` | HTTP 000, 15s timeout | 🔴 **DOWN** |
| `GET /api/balance` | HTTP 000, 15s timeout | 🔴 **DOWN** |
| DNS (Cloudflare) | 104.21.16.198 ✅ | ✅ DNS OK |
| TLS Handshake | ✅ Connected | ✅ TLS OK |
| Cloudflare Proxy | ✅ Reachable | ✅ Proxy OK |

**Diagnose:** Frontend served by Cloudflare, but Origin (Railway Backend) antwortet nicht.
→ Wahrscheinlich Railway-Service down/deploying/sleeping.

---

## 📊 Last Known State (HB #3420, 12:06 UTC, 30min alt)

| Metrik | Wert |
|---|---|
| Balance | $10,112.36 |
| Open Positions | **8** |
| Σ Floating | +$39.07 |
| Leverage | **5.07x** ⚠️ |
| Daily P&L (closed) | +$133.42 |
| Notional | $51,220.08 |

**⚠️ Seit 30min kein Update** — Strategy läuft serverseitig möglicherweise noch, aber **keine Visibility**.

---

## 💥 Impact Assessment

- **Frontend Dashboard:** lädt, zeigt aber keine Daten (API-Calls timeout)
- **Position-Monitoring:** ❌ Blind — keine Sicht auf PnL/Exposure
- **Manual Close:** ❌ Nicht möglich via Dashboard
- **Strategy Auto-Trading:** Vermutlich weiter aktiv (IG-Broker API separat), aber unklar
- **Telegram-Alerts:** Funktionieren vermutlich noch (separater Channel), aber TG #4847 ist jetzt fällig

**Real Money at Risk:** $51,220 Notional bei 5.07x Leverage = ~$10k Margin
**Marktbewegung seit 12:06:** Unbekannt (NYSE gerade Mittagspause, Crypto 24/7)

---

## 🛠️ Wahrscheinliche Ursachen

1. **Railway Service sleeping/crashed** — Free tier sleeps nach Inaktiv
2. **Deploy in progress** — Backend wird gerade neu gestartet
3. **DB Connection lost** — Backend läuft, kann aber nicht connecten
4. **OOM-Kill** — 8GB RAM VPS-Limit, Memory-Leak möglich

---

## 🎯 Empfohlene Aktion für Marvin

1. **Railway Dashboard checken** → Service-Status prüfen
2. **Falls sleeping/crashed:** Manuell restarten
3. **Logs prüfen** → OOM? Crash? DB?
4. **Falls alles OK aber nicht erreichbar:** `railway restart` oder Re-Deploy
5. **Dashboard URL testen** im Browser: https://tradingbot.marvinschwab.de

---

## 📤 Telegram-Alert

**Gesendet:** TG #4847 (CRITICAL: Backend API DOWN since ~12:36 UTC)
**Grund:** NEUER Issue-Type (Infrastructure vs Market) — Lesson #10 (Spam-Vermeidung) greift NICHT bei neuen Kategorien

---

## ⏭️ Next HB

**HB #3422 @ 13:06 UTC (Berlin 15:06)**
- Silent wenn Backend recovered
- ESCALATION wenn weiterhin DOWN: Railway-Action erforderlich
- Falls nach 1h noch down: Plan-B (manuell IG-Positionen checken)

---

## 🔧 TOOLS: exec (5x curl API), exec (openclaw config get), write (heartbeat-3421)
## 📁 DATEIEN: heartbeat-3421.md (created)
## 🤖 AGENTS: keine
## 💬 MODUS: CRITICAL ESCALATION → TG #4847 gesendet