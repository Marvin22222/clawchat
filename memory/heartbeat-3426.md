# Heartbeat #3426 — 2026-07-01 16:06 UTC (18:06 Berlin)

## ✅ Backend RECOVERED

**Status:** UP — alle API endpoints antworten wieder
- `/api/health` → `{"service":"trading-bot-api","status":"ok"}`
- `/api/metrics` → 200 OK in <30s
- `/api/trades` → 200 OK, 6 Positionen
- `/api/balance` → $10,976.61

**Outage-Dauer:** ~14:55–16:00 UTC (≈65 min) — 2. Outage heute nach HB3421 (12:36 UTC)

---

## 📊 State vs. HB#3424 (15:06 UTC)

| Metric | HB#3424 | HB#3426 | Δ |
|---|---|---|---|
| Balance | $10,956.99 | **$10,976.61** | **+$19.62** ✅ |
| Open Positions | 8 | **6** | -2 (closed during outage) |
| Floating PnL | +$289.54 | see below | — |

**Metrics (all-time, capital.com):**
- Total: 1217 trades, 480W/731L (39.4% WR), PF 0.87, totalProfit -$457.88
- Avg Win $6.12, Avg Loss -$4.64, Best $309, Worst -$120.64

---

## 🟢 Aktuelle 6 Positionen

| Symbol | Dir | Entry | Current | PnL $ | PnL % | Age |
|---|---|---|---|---|---|---|
| **BTCUSD** | BUY | $58,426.20 | $60,114.00 | **+$28.75** | +5.00% | 1d+ alt |
| **ETHUSD** | BUY | $1,609.24 | $1,617.57 | **+$15.23** | +0.81% | neu 15:10 |
| **META** | BUY | $615.49 | $619.13 | **+$19.27** | +2.55% | ~2h |
| **AMZN** | BUY | $239.29 | $241.995 | **+$60.70** ⭐ | +4.84% | ~2h |
| **NVDA** | SELL | $194.24 | $196.925 | **-$81.28** 🔴 | -6.19% | ~2.5h |
| **AAPL** | SELL | $294.87 | $295.59 | **-$22.45** | -1.16% | neu 15:35 |

**Sum floating (calc):** ≈ +$20.22 (war +$289 in HB3424 — 2 closed, NVDA deutlich schlechter, AAPL flipped)

---

## 🔄 Changes since HB3424

**Geschlossen während Outage (oder kurz davor):**
- AAPL BUY (war Top-Winner +$104) — close @ ATH vermutlich
- 1 weitere Position (ungewiss welche — alte Liste war: BTC, NVDA, AAPL, AMZN + 4 weitere nicht im state dokumentiert)

**Neu eröffnet während/nach Outage:**
- **AAPL SELL @15:35:55** @ $294.87 — Direction FLIP nach Close
- **ETHUSD BUY @15:10:07** @ $1,609.24 — neuer Entry
- META + AMZN tauchten bereits in HB3424 auf

**NVDA deutlich schlimmer:** $-46.85 → **-$81.28** (−74% schlechter, jetzt -6.19% vs -3.57%)
- Bots SELL läuft gegen ihn — close überwachen

---

## 🌤️ Wetter Albstadt

- Jetzt: **20°C, leicht bewölkt**, Wind 4 km/h
- Heute: High 20° / Low 14°
- Nachmittag: **Patchy rain nearby** — leichter Regen möglich

---

## 🚨 Outage-Pattern Anomaly

**2. Outage heute, identisches Pattern** (HB3421 12:36 + HB3424/3426 heute):
- Frontend HTTP 200 OK (~67ms)
- /api/* alle timeout 8-30s
- → Deutet auf **Backend-Container-Issue**, nicht auf Railway-Platform

**Lesson #19 bestätigt:** Systemisches Problem wahrscheinlich (Memory-Leak, OOM-Repeat, oder DB-Pool-Exhaustion)
- **Backend selbst heilt automatisch** (beide Outages resolved ohne manuellen Restart)
- Trotzdem empfehlenswert: Railway Logs checken für OOM-Killer oder restart-count
- Optional: Auto-Restart-Schedule (z.B. täglich 03:00) zur Vorbeugung

---

## ⏭️ Next HB

**HB #3427 @ 16:36 UTC (Berlin 18:36)**
- Normal-Modus, silent wenn nichts auffälliges
- NVDA -6.19% im Auge behalten — Stop-Distance checken
- Wochenrückblick: Mittwoch = Heute Tag 3 der Woche, daily PnL continuing

---

## 🔧 TOOLS: exec (curl 4x status, wttr.in weather), read (heartbeat-3424, state), write (this file, state, memory daily)
## 📁 DATEIEN: heartbeat-3426.md, heartbeat-state.json, memory/2026-07-01.md (update)
## 🤖 AGENTS: keine
## 💬 MODUS: RECOVERY CONFIRM — kein TG nötig (Lesson #14 silent for non-outage recovery + 5 unacked TGs)
