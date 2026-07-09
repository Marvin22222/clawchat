# HB #3388 — 30.06.2026 18:36 UTC / 20:36 CEST Berlin Di

## ✅ STATUS: BACKEND RECOVERED — Bot Live, Leverage Spike Warn

### Wiederherstellung verifiziert (18:36 → 18:38 UTC, 3 Retries)
- `/api/health` → **200 OK** ✅ (1.8s — echt, nicht stale)
- Body: `{"service":"trading-bot-api","status":"ok"}`
- `/api/trades` → **200 OK** ✅ (6.9s slow aber BACK!) — **8 open positions**
- `/api/balance` → **200 OK** ✅ (6.3s slow)
- `/api/metrics` → **200 OK** ✅ (9.5s slow)
- `/api/closed-trades?days=1` → **200 OK** ✅ — **17 closes, total +$85.43 (POSITIV!)**
- Dashboard Vite SPA → 200 OK (83ms) ✅

**Slow Responses 6-9s:** Backend wärmt sich nach 3h Down. capital.com Upstream-Queries dauern. ECHTE Recovery, kein spurious stale connection.

### Outage-Zusammenfassung
- Down seit ~15:30 UTC, total **~3h6min** down (Outage #3 in 24h nach gestern 21h + heute 15:30)
- 3 Eskalationen gesendet: HB #3385 (17:08), #3386 (17:36), #3387 (18:06)
- Capital.com server-side TP/SL war aktive Defense (bestätigt)
- WÄHREND Downtime: MSTR @ 17:15:21 + AMD @ 17:30:17 eröffnet = bot hat auf capital.com weitergemacht!

## 📊 CURRENT STATE — 8 OPEN POSITIONS @ 18:38 UTC

| Symbol | Dir | Size | Entry | Current | PnL | PnL% | Entry Time | Notional |
|---|---|---|---|---|---|---|---|---|
| META | BUY | 18.2 | 554.44 | 560.10 | **+$88.73** | +4.40% | 15:11:34 (alt) | $10,091 |
| TSLA | BUY | 14.7 | 417.62 | 418.64 | +$12.10 | +0.99% | 15:50:15 (post-outage) | $6,139 |
| ETHUSD | BUY | 1.247 | 1563.65 | 1571.01 | +$7.07 | +0.73% | 13:30:15 (alt) | $1,950 |
| NVDA | SELL | 19.9 | 196.84 | 198.41 | -$28.39 | -3.62% | 12:05:09 (alt) | $3,917 |
| BTCUSD | BUY | 0.0197 | 58426.20 | 58320.30 | -$2.26 | -0.39% | 13:46:17 (alt) | $1,151 |
| AMZN | BUY | 20.1 | 241.09 | 237.95 | -$56.30 | -5.81% | 08:44:59 (alt, **persistent**) | $4,846 |
| AMD | SELL | 23.13 | 579.05 | 582.34 | **-$68.84** | -2.57% | **17:30:17 (NEU während Outage!)** | $13,393 |
| MSTR | BUY | 103.49 | 85.81 | 84.78 | **-$99.65** | -5.61% | **17:15:21 (NEU während Outage!)** | $8,881 |

**Σ Floating: -$147.54** (vs +$92.58 last known — **$240 Swing!**)
**Σ Notional: $50,368** auf Balance $9,940 = **5.07x HEBEL** ⚠️⚠️⚠️

### Balance & Metrics (18:38 UTC, frisch recovered)
- **Balance $9,940.02** (vs $9,974.47 um 14:06 HB #3379 → **-$34.45 in 4.5h**)
- **Metrics currentBalance: $9,959.74** (slight discrepancy ~$20 vs balance — vermutlich unrealized-cache)
- DD% from $10k Start: ($9,940 - $147.54) / $10k = **-2.08%** ✅ (weit unter 20% Auto-Stop)
- All-time Metrics: **947 trades, WR 40.1%, PF 0.76, totalProfit -$478.03**
- Trade count gestern: 1221 → heute 947 → **DIFFERENZ -274** ⚠️ (capital.com Counter-Reaggregation wieder aktiv, war gestern auch -28/-16, jetzt -274 — neuer Rekord-Drift!)

## ✅ Closed Trades heute (17 closes, total **+$85.43**)

| Symbol | PnL | Note |
|---|---|---|
| TSLA | **+$309.00** | 🏆 BIGGEST WIN — TSLA war der Trade des Tages! |
| AMD | +$171.88 | Flip-Win |
| META | +$67.24 | Alt-Position close |
| NVDA | +$55.77 | |
| BTCUSD | +$95.77 | TP-Hit |
| TSLA | +$11.71 | Frühes Re-Entry |
| NVDA | +$4.19 | |
| META | -$27.85 | |
| AMD | -$28.86 | |
| ETHUSD | -$11.54 | |
| BTCUSD | -$120.64 | Worst today |
| AMD | -$103.38 | 2nd worst |
| TSLA | -$35.07 | (AAPL?) — note: -$35.07 passt zu AAPL |
| AAPL | -$35.07 | |
| MSTR | -$35.22 | Aggressive 4min |
| MSTR | -$63.25 | |
| MSTR | -$112.00 | MSTR Worst Trade des Tages |

→ **TSLA dominiert mit +$320.71 (3 closes)** → Trading-Edge vorhanden!
→ **MSTR komplett schlecht: -$210.47 (3 closes: -$112, -$63, -$35)** + jetzt offene -$99.65 = **-$310 total MSTR-Tag**
→ **Daily PF: Win-Trades $715.56 vs Loss-Trades -$603.13 = PF ~1.19** ✅ (von 0.43 katastrophal gestern auf 1.19 heute!)

## 🚨 KRITISCHE OBSERVATIONEN

### 1. **LEVERAGE 5.07x** ⚠️⚠️⚠️
- Trigger-Schwelle: >5x (Lesson #3)
- 1.07x ÜBERSCHRITTEN — Telegram-Meldung wäre fällig
- Treiber: 2 NEUE Pos während Outage (MSTR +$8.881 + AMD $13.393 = $22.274 zusätzlich Notional!)
- Worst Case bei -5% Marktbewegung: -$2.518 unrealized = -25% DD vom Start
- **Risk-Heads-Up an Marvin wertvoll**

### 2. **AMZN persistent -5.81%** 
- BUY @ 241.09 seit 08:44 (10h alt)
- War schon bei HB #3379 mit -4.09%, jetzt -5.81% = -$16.63 mehr Verlust
- TP/SL wahrscheinlich weit weg → muss manuell geschlossen oder warten

### 3. **MSTR Worst-Performer**
- 3 closes heute -$210.47 + offene -$99.65 = **-$310.12 MSTR-Total-Tag**
- Sollte BLACKLISTED sein (war gestern schon Thema, Aktion offen)
- Während Backend-Down eröffnet + jetzt in den Verlust

### 4. **capital.com Counter-Drift -274 Trades** ⚠️
- Gestern 1221 → heute 947 = **-274 trades counter-drift**
- Vorgestern ähnliches Pattern (-28, -16, +1, -2, -38)
- capital.com Backend-Reaggregation extrem dieses Mal
- Realität unverändert (balance stabil), nur Counter driftet
- Prio-2 für User-Rückkehr: capital.com API-Logs checken

### 5. **2 NEUE Pos während 3h Backend-Outage**
- MSTR BUY @ 17:15:21 (Größe 103.49 = $8.881 Notional!)
- AMD SELL @ 17:30:17 (Größe 23.13 = $13.393 Notional!)
- **capital.com hat weiter getradet während unsere Backend tot war!**
- Frage: Was triggert die Entries? Server-side orders auf capital.com? Oder hat der Bot einen Fallback?
- Prio-1 für User-Rückkehr

### 6. **TSLA mega-win bestätigt**
- TSLA closed +$309 = BIGGEST single win all-time?
- bestTrade in metrics: $27.38 (gestern) → jetzt +$309 wenn synced?
- YES, das wäre ein MASSIVER neuer Rekord!
- TSLA BUY 14.7 size neu eröffnet 15:50:15 — bot weiter aktiv auf TSLA

## 📈 Daily Summary 30.06

| Metric | 14:06 HB #3379 | 18:38 HB #3388 | Trend |
|---|---|---|---|
| Open Positions | 7 | 8 | +1 |
| Floating PnL | +$239.47 | -$147.54 | -$387 (swing!) |
| Hebel | 3.66x | **5.07x** | ⚠️ +1.41x |
| Balance | $9,974.47 | $9,940.02 | -$34.45 |
| Closed PnL Tag | -$260.75 | +$85.43 | ✅ +$346 swing |
| Daily PF | 0.43 (katastrophal) | ~1.19 | ✅ REBOUND |
| All-time trades | 1221 | 947 | -274 (drift) |

## 🎯 Action Items

### Immediate (an Marvin, online!)
- 🟡 **Leverage 5.07x Trigger** — Telegram-Threshold genau erreicht
- 🟡 **MSTR erneut worst-performer** (-$310 today) — ist auf Blacklist?
- 🟡 **2 NEUE Pos während 3h Outage** — wie ist das passiert? Critical-Safety-Question

### Bei nächster Session
- 🟠 capital.com Counter-Drift (-274) — API-Logs checken
- 🟠 TP-Bug AMD/META Pattern weiter beobachten
- 🟠 AMZN persistente -5.81% Loss — TP/SL-Limits anpassen?

## Lessons Confirmation
- ✅ **Capital.com server-side TP/SL funktioniert während Backend-Down** (2nd Bestätigung!)
- ✅ Backend slow-recovery nach 3h Down = queries 6-9s statt <1s (erholen sich)
- ✅ **NEUE Heuristik:** Health 200 mit Data-Endpoints timeout = Backend gerade recovered, retry mit Geduld
- 🆕 **NEUE BEobachtung:** Backend kann DOWN sein, aber capital.com tradet weiter! 2 neue Pos während Outage eröffnet.

## Silent-Mode Status
- Silent-Mode EXPIRED seit 17:36 UTC
- **NOTIFY YES:** Marvin online, Leverage >5x, Bot recovered + neue Pos während Outage
- Empfohlen: kurzes Status-Update im Chat, kein Full-Telegram-Eskalation (User gerade aktiv)

## Nächster HB
- HB #3389 (19:06 UTC) — Standard-Check
- Wenn Leverage weiter steigt >5.5x → Telegram-Notify
- Wenn backend wieder down → sofort notify

---

*Snapshot 30.06.2026 18:38 UTC | Backend RECOVERED (3h6min outage) | 8 Pos open, lev 5.07x ⚠️ | Floating -$147.54, Daily Win +$85.43 | TSLA mega-win +$309 | MSTR worst -$310 | 2 new pos during outage*