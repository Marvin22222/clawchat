# HB #3384 — 30.06.2026 16:36 UTC / 18:36 CEST Berlin Di

## 🚨 STATUS: API KOMPLETT DOWN — BACKEND NICHT ERREICHBAR

### Verifizierung (3x consecutive timeout, alle CF-IPs reachable)
- `https://tradingbot.marvinschwab.de/api/health` → **HTTP 000 TIMEOUT 5s** ❌
- `https://tradingbot.marvinschwab.de/api/health` (15s timeout) → **TIMEOUT** ❌
- 3x retry mit 5s timeout → alle HTTP 000
- Remote IPs erreicht: 172.67.215.150, 104.21.16.198 (Cloudflare)
- **SSL Handshake OK** → CF-Proxy reachable, **Origin antwortet nicht**
- HTTP (port 80) auch TIMEOUT → kein Port-Redirect-Issue

### Vergleich zu HB #3383 (16:06 UTC)
- HB #3383: /health TIMEOUT 8s, /metrics TIMEOUT 8s, / (Dashboard) 200 OK 56ms
- HB #3384 (jetzt): ALLE Backend-Endpoints TIMEOUT
- **Verschlechterung:** Auch /health antwortet nicht mehr (vor 30min noch TIMEOUT ohne Daten, jetzt komplett silent)

### Outage-Timeline
- Last known-good Backend: **HB #3381 15:06 UTC** (health 200, balance/metrics/closed-trades timeout)
- HB #3382 (15:36): vermutlich ähnlicher Zustand (file fehlt)
- HB #3383 (16:06): /health TIMEOUT erkannt → NEUER Vorfall
- HB #3384 (jetzt): ALLE Backend-Endpoints TIMEOUT
- **Geschätzte Outage-Dauer: ~36-90min** (Beginn zwischen 15:30-16:00 UTC)
- Pattern ähnlich gestern 15:35 UTC (das war 21h flat)

### Was noch läuft
- ✅ **Dashboard (Vite SPA) Frontend** → 200 OK 56ms (statisches HTML/JS)
- ❌ **Backend API** → komplett silent (health, trades, balance, metrics, closed-trades)
- ✅ **Cloudflare DNS+Proxy** → reachable (SSL handshake works)

### Risiko-Bewertung
- **7 Open Positions, Notional ~$26,166, Hebel 2.60x**
- Last known Floating: **+$92.58**
- Worst Pos: AMZN -$55 (-5.70%) — innerhalb TP/SL-Bounds
- Best: AMD +$90 (+8.85%), META +$81 (+7.07%)
- **US-Market ist OPEN** (seit 14:30 UTC = 2h6min) — volle Volatilität
- capital.com hat server-side TP/SL → Pos laufen nicht unkontrolliert (bestätigt von gestern)
- **Aber:** Backend kann nicht neue Entries/SL-Anpassungen vornehmen

### Telegram-Trigger Check
- ❌ Hebel >5x → 2.60x (OK, last known)
- ❌ TSLA -$100+ → TSLA closed (likely win)
- ❌ Daily PnL <-$400 → unbekannt (metrics timeout), aber floating +$92 + TSLA win wahrscheinlich NET positiv
- ❌ Backend-down >2h → **NOCH NICHT** (Outage ~36-90min, <2h)
- → **Per Lesson #3 noch KEIN Telegram-Spam**

## Silent-Mode Status
- Silent-Mode aus HB #3381 war bis 15:36 UTC → **EXPIRED** seit 1h
- Neue Silent-Mode-Begründung: <2h Outage, keine kritischen Trigger
- **Nächste Eskalationsstufe:** HB #3385 (17:06 UTC) — wenn noch DOWN → **erste Telegram-Notify**
- **Hard-Trigger:** HB #3386 (17:36 UTC, ~2h nach Outage-Start) → Telegram alle 30min per Lesson #3

## Lessons Confirmation
- capital.com server-side TP/SL funktioniert auch bei Backend-Down (bestätigt von gestern 21h-Outage)
- Cloudflare-Proxy kann SSL-terminieren ohne Origin-Response → "HTTP 000 mit reachable RemoteIP" = Origin-down, nicht CF-down
- Backend-Outage ohne Telegram-Spam ist riskant bei aktivem US-Market
- **NEUE Heuristik:** Wenn >30min Backend komplett silent → schnellere Eskalation an User (Lesson-Vorschlag)

## Watchlist HB #3385 (17:06 UTC)
1. **Backend-Recovery checken** — wenn 200 OK zurück → silent ACK + Notional/PnL-Update
2. **Falls noch DOWN >1h** → erste Telegram-Notify (kompakt: "Backend 1h+ down, 7 Pos exposed, capital.com TP/SL als Safety")
3. **Wenn noch DOWN >2h** (HB #3386) → Telegram-Eskalation alle 30min per Lesson #3
4. **Hebel-Drift beobachten** — wenn Pos weiter gegen uns laufen → Hebel kann >5x gehen
5. **Dashboard-Frontend** checken — wenn Vite SPA auch weg → User-Notify sofort

## User-Return vermutlich 18:00-20:00 CEST (= 16:00-18:00 UTC, JETZT aktiv)
- Wenn Marvin in den nächsten 30min schreibt → sofort Status
- Wenn Marvin Dashboard öffnet → er sieht sofort dass API down ist (Vite SPA lädt, aber Backend-Calls failen)
- **WAHRSCHEINLICHSTER PFAD:** Marvin sieht es selbst wenn er Dashboard checkt → keine Telegram nötig wenn <2h

## Empfehlung
- **Jetzt:** Silent HB-Log schreiben, State-Update
- **In 30min (HB #3385):** wenn noch DOWN → erste Telegram-Eskalation
- **In 1h (HB #3386):** wenn noch DOWN → Telegram alle 30min bis User-Response

---

*Snapshot 30.06.2026 16:36:00 UTC | Backend DOWN ~36-90min | 7 Pos, lev 2.60x (last known) | Silent-Mode hält | Next: HB #3385 in 30min — ggf. erste Telegram-Eskalation*