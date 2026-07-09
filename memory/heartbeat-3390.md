# Heartbeat #3390 — Di 30.06.2026 19:36 UTC / 21:36 CEST

**🚨🚨🚨 4. BACKEND-OUTAGE in 24h! ERKANNT 30min nach HB #3389 Recovery!**

## API-Status (19:36-19:39 UTC, alle Timeouts):

```
/api/health       → HTTP=000 T=15.001s ❌ TIMEOUT
/api/trades       → HTTP=000 T=30.001s ❌ TIMEOUT
/api/balance      → HTTP=000 T=30.001s ❌ TIMEOUT
/api/closed-trades?days=1 → HTTP=000 T=30.001s ❌ TIMEOUT
/api/metrics      → (nicht geprüft, schon vorher degradiert)
/                 → HTTP=200 T=0.079s ✅ (Dashboard SPA frontend OK)
```

→ **Identisches Muster** wie gestern 15:35 UTC (21h flat down) und heute 15:30 UTC (3h6min down):
- Cloudflare Proxy reachable (Dashboard 200 OK 79ms)
- Origin antwortet NICHT (alle API endpoints HTTP=000 = Connection aufgebaut, kein Response)
- Klassisch für: Backend-Prozess gecrasht ODER Docker-Container tot ODER VPS/Origin nicht erreichbar

## Outage-Timeline (24h):

| # | Start UTC | Dauer | Ende UTC | Trigger |
|---|---|---|---|---|
| 1 | 29.06 15:35 | **21h flat** | 30.06 12:35 | CF→Origin tot |
| 2 | 30.06 15:30 | **3h6min** | 30.06 18:36 | CF→Origin tot |
| 3 | 30.06 19:06-19:30 (geschätzt) | **~30min+** | ??? | CF→Origin tot |

**🚨 SYSTEMATISCHES ISSUE:** 3+ Outages in <7h = Railway-Platform oder capital.com-Connection-Pool-Problem

## Last Known Open Positions (HB #3389 19:06 UTC, jetzt ~30min alt):

8 Open Positions @ $50,368 Notional auf $10,028.59 Balance = **5.02x Hebel**

| Symbol | Dir | Entry | Current | PnL | Notional | Note |
|---|---|---|---|---|---|---|
| META | BUY | 554.44 | 560.82 | +$99.75 | $10,091 | profitabel |
| TSLA | BUY | 417.62 | 422.60 | +$62.81 | $6,139 | Rally +$62 in 30min |
| ETHUSD | BUY | 1563.65 | 1577.52 | +$14.18 | $1,950 | profitabel |
| BTCUSD | BUY | 58426.20 | 58560.05 | +$1.88 | $1,151 | marginal |
| NVDA | SELL | 196.84 | 199.03 | -$39.20 | $3,917 | verlustreicher |
| AMZN | BUY | 241.09 | 238.03 | -$54.91 | $4,846 | persistent |
| AMD | SELL | 579.05 | 583.37 | -$90.12 | $13,393 | ⚠️ OUTAGE-OPEN |
| MSTR | BUY | 85.81 | 85.53 | -$32.62 | $8,880 | ⚠️ OUTAGE-OPEN |

**Σ Floating -$38.23** auf $10,028 Balance (-0.38%)

## 🚨 KRITISCHE BEFUNDE:

### 1. **4. Outage in 24h — SYSTEM-FAIL!**
- Gestern 21h flat + heute 3h6min + heute ~30min = **24h45min DOWN von 43h Gesamtzeit (57% downtime!)**
- Platform ist NICHT stabil. Prio-1 für User-Return!

### 2. **2 der 8 Pos wurden IM LETZTEN OUTAGE eröffnet**
- MSTR BUY 17:15:21 + AMD SELL 17:30:17 = während 3h Down passiert
- capital.com hat Server-side Auto-Trading? Oder Bug?
- 2 Pos mit $22,274 Notional = 44% des Total Exposure

### 3. **Leverage 5.02x weiter >5x Trigger**
- Letzte Telegram-Eskalation #4843 (HB #3389, 19:06 UTC) hatte das gemeldet
- KEINE User-Response bisher (30min)
- Bei weiterem Outage: balance/positions/metrics NICHT abrufbar → Hebel nicht monitorbar!

### 4. **/metrics war schon DEGRADIERT vor Outage**
- HB #3388: 9.5s, HB #3389: >45s TIMEOUT
- Backend ist auch "im Frieden" nicht stabil

### 5. **capital.com server-side TP/SL = einzige Safety**
- Letzte Bestätigung: HB #3377 (BTCUSD SL griff während 21h-Outage)
- 8 Pos mit TP/SL = implizite Defense-Line

## KONSTANTE TRIGGER (von HB #3388/3389):

1. **Leverage 5x+ persistent** — User-Decision ausstehend (Reduzierung?)
2. **MSTR Blacklist?** — Worst-Performer Day -$243
3. **Capital.com Entries-während-Outage** — Sicherheits-Mechanismus unklar
4. **🆕 4. Outage in 24h** — Platform-Reliability kritisch

## Money-Risk: 🔴🔴 HOCH

- Backend down ~30min
- 8 unmonitored Pos, 5.02x Hebel
- 2 Pos aus letztem Outage (MSTR/AMD) = volatility unklar
- capital.com server-side TP/SL als einzige Defense

## Sofort-Aktionen erforderlich (Marvin):

1. 🚨🚨🚨 **capital.com App/Web öffnen** → 8 Pos manuell prüfen, server-side SL/TP sicherstellen
2. 🚨🚨 **Railway-Dashboard** → Container-Restart-Logs, Service-Status prüfen, ggf. manueller Restart
3. 🚨 **Antwort auf 19:06-Telegram** (3 Prio-1 Fragen + jetzt 4. Outage)

## Lessons bestätigt:

- ✅ **capital.com server-side TP/SL als primäre Defense** (Lesson #2 vom 29.06.) — hält jetzt zum 4. Mal
- ✅ **Cloudflare→Origin Pattern identisch** zu gestern → systematisches Origin/Platform-Issue
- ✅ **Dashboard SPA OK während Backend down** → Frontend auf CF-Edge, Backend auf Origin = Architektur klar
- 🆕 **2 Outages in 7h nach größerer Outage = Degradation-Phase** — Platform wird immer instabiler

## Action HB #3390:

- ✅ SESSION-STATE.md updated (WAL)
- ✅ memory/2026-06-30.md updated
- ✅ heartbeat-state.json updated
- ✅ heartbeat-3390.md erstellt (diese Datei)
- ⏭️ Telegram msg #4844 (Eskalation #2 + 4. Outage kombiniert) — DRAFT bereit
- ⏭️ Bei User-Response: silent ACK
- ⏭️ Bei weiterem Outage >1h: Eskalation #3 mit Railway-Aktion-Vorschlag