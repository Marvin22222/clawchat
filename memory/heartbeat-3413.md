# HB #3413 — 2026-07-01 08:06 UTC (Berlin 10:06)

## 🚨 MAJOR STATE-CHANGE: 2 → 8 Pos in 30min, Leverage 0.295x → 5.10x

### API Status (alle 200 OK <230ms)
- `/health` → 200 81ms ✅
- `/balance` → 200 212ms ✅ — **$10,060.91** (-$36.54 vs HB3412 $10,097.45)
- `/trades` → 200 225ms ✅ — **8 OPEN POS** (vs 2!)
- `/metrics` → 200 ~200ms ✅ — 1224T, WR 39.5%, PF 0.86, currentBalance $10,060.91
- `/closed-trades?days=1` → 200 OK — 32 closes, totalPnL $0.00 (cache-lag), PF 0.00 (cache-lag — Morning-TG said +$136)

### Position Explosion: 6 NEW in 5min (08:00:37-08:05:27 UTC)

| Symbol | Dir | Entry | Cur | PnL | % | Size | Notional | Entry Time |
|---|---|---|---|---|---|---|---|---|
| TSLA | BUY | 418.00 | 417.255 | -15.69 | -1.09% | 17.2 | $7,177 | 08:00:37 |
| AMZN | BUY | 238.75 | 238.72 | -5.53 | -0.39% | 30.0 | $7,162 | 08:00:40 |
| AMD | SELL | 574.95 | 573.205 | +9.88 | +0.69% | 12.52 | $7,177 | 08:00:48 |
| META | BUY | 562.72 | 562.205 | -8.56 | -0.51% | 14.79 | $8,313 | 08:03:01 |
| AAPL | BUY | 289.34 | 289.37 | -4.79 | -0.29% | 28.73 | $8,313 | 08:03:04 🆕 |
| MSTR | BUY | 87.12 | 87.12 | -12.35 | -0.60% | 117.34 | $10,222 | 08:05:27 ⚠️ |
| ETHUSD | BUY | 1577.68 | 1575.505 | -3.10 | -0.34% | 1.158 | $1,824 | 07:25 (HB3412) |
| BTCUSD | BUY | 58426.20 | 58692.55 | +4.17 | +0.72% | 0.0197 | $1,156 | 30.06 13:46 |

**Σ Notional $51,347 / Balance $10,060.91 = 5.10x LEVERAGE** ⚠️⚠️
**Σ Floating -$30.97** (vs +$0.65 vor 30min = -$31.62 swing)

### Critical Concerns

1. **MSTR RE-ENTRY trotz Blacklist-Kandidat** 🔴
   - MSTR BUY @87.12, size 117.34 = $10,222 notional (allein 19.9% Balance!)
   - Gestern MSTR-Tag-Total -$310 (worst performer)
   - Blacklist-Diskussion im Morning-TG noch offen
   - Aber: gestern close +$88 nach Achterbahn → Strategie "sieht" MSTR als Opportunity

2. **AAPL = NEUES SYMBOL** 🆕
   - Noch nie in offenen Pos gesehen (zumindest nicht in letzter Zeit)
   - BUY @289.34, size 28.73 = $8,313 notional
   - Strategie-Suite erweitert?

3. **5x Leverage Trigger RE-HIT** ⚠️
   - Vor 30min: 0.295x (safe)
   - Jetzt: 5.10x
   - Telegram #4845 gesendet (msg #4845)
   - Frage an Marvin: Cap auf 3-4x reduzieren?

4. **6 Entries in 5min Burst**
   - 08:00:37 - 08:05:27 UTC = 4min50s
   - Avg 49s zwischen Entries
   - Sieht aus wie Strategy-Signal-Burst (vielleicht Market-Open Effekt)

### Re-Entry Pattern Analysis
Alle 4 Re-Entries (TSLA, AMZN, AMD, META) waren gestern auch offen:
- TSLA: gestern mega-win $309 close, heute wieder BUY
- META: gestern +$101 profit close, heute wieder BUY
- AMZN: gestern -$56 close, heute wieder BUY (Stop-Out wurde ignoriert?)
- AMD SELL: gestern -$54 close, heute wieder SELL

→ Strategy ignoriert Loss-History, treated jedes Signal als unabhängig

### Backend Status
- Alle Endpoints <230ms (HOT)
- Total trades counter: 1224 (vs 1234 gestern = Counter-Drift -10 weiter)
- Keine Outage-Symptome

### Lessons
- ✅ Lesson #8 (NEU): 5min-Burst-Entries triggern 5x-Leverage-Warning rapid — Telegram innerhalb 5min nötig, nicht alle 30min
- 🆕 Strategy re-entered gestern-closed Pos ohne Rücksicht auf Loss-History
- 🆕 AAPL = neue Symbol-Suite-Erweiterung, Strategie-Pool wächst

### Telegram Status
- ✅ **Telegram msg #4845** gesendet (HTML)
- Inhalt: 5x Trigger RE-HIT + 6 neue Pos + MSTR Re-Entry Warnung + AAPL neu + Hebel-Cap-Frage
- Marvin awake (Berlin 10:06), keine Antwort auf Morning-TG (2h6min)

### Mode: 🔔 ESCALATION_MODE (5x Trigger re-hit, MSTR blacklist-candidate re-entry, new symbol AAPL)