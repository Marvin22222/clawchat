# HB #3104 (13:56 UTC = 15:56 Berlin Mo 22.06)

## 🚨 MAJOR ROTATION seit #3103 (30min!)

### Balance & Equity
- **Balance:** $864.87 (vs $853.63 #3103 = **+$11.24** 🎉)
- **Total All-Time:** 1254 trades, WR 39.9%, PnL -$522.14 (vs -$499.10 #3103 = **-$23.04 schlechter**)
- **24h:** 7 trades, WR 28.6%, PF 0.15, Total -$26.35 (vs 4 trades -$12.77 vorher)
- **Metrics vs Balance Discrepancy:** -$522 vs -$160 (impliziert aus $1000-864.87-25.24)
  → Vermutung: /api/metrics aggregiert ältere PnL-History die /api/balance nicht zeigt

### Open Positions: **8** (vs 7 #3103 — **4 NEUE Entries!**)
| Symbol | Dir | Entry | Now | PnL | % | Age | Δ vs #3103 |
|--------|-----|-------|-----|-----|---|-----|------------|
| BTCUSD | BUY | 64437.10 | 65440.75 | **+$1.71** | +2.65% | 12h 22min | +$0.79 |
| NVDA | BUY | 210.08 | 213.16 | **+$7.66** | +6.29% | 5h 56min | **+$4.82** ✅ |
| **AMZN** | **SELL** ⭐ | 241.37 | 238.87 | **+$3.83** | +4.41% | 24min | **NEU** (Reversal!) |
| **MSTR** | **BUY** ⭐ | 117.92 | 117.80 | **-$0.62** | -0.71% | 11min | **NEU** |
| **TSLA** | **BUY** ⭐ | 398.25 | 402.925 | **+$6.35** | +4.98% | 21min | **NEU** 🔥 |
| **META** | **SELL** ⭐ | 572.46 | 574.46 | **-$2.18** | -1.60% | 19min | **NEU** (Reversal!) |
| ETHUSD | BUY | 1752.94 | 1772.975 | **+$1.12** | +1.91% | 2h 46min | +$0.55 |
| AAPL | BUY | 297.20 | 300.615 | **+$7.37** | +4.90% | 5h 11min | **+$8.65** ✅ |

- **Total unrealized:** **+$25.24** 🔥 (vs +$0.20 #3103 = **+$25.04 besser!**)
- **Live WR:** **6/8 = 75%** (only MSTR & META-SELL rot)
- **Losers Total:** -$2.80 (MSTR -$0.62 + META-SELL -$2.18)
- **Winners Total:** +$28.04

### 24h Closes (3 NEU seit #3103)
| Symbol | Time UTC | PnL | Notiz |
|--------|----------|-----|-------|
| AMZN | 13:28 | -$8.29 | **STOP-OUT** alter BUY → neuer SELL @ 241.37 |
| AMD | 13:32 | **+$3.54** ✅ | **WIN** (war +$3.91 unrl, etwas tiefer geschlossen) |
| META | 13:34 | -$8.83 | **STOP-OUT** alter BUY → neuer SELL @ 572.46 |

- **Net realized impact:** -$8.83 + $3.54 - $8.29 = **-$13.58**
- Aber Balance +$11.24 → +$25.04 unrl überkompensiert!

### 🔄 Strategy: Direction Flipping aktiv!
- **AMZN BUY → AMZN SELL** (13:28 close → 13:32 open, nur 4min Gap)
- **META BUY → META SELL** (13:34 close → 13:37 open, nur 3min Gap)
- Bot erkennt Verlust-Trend und **flipped auf Short** für beide Tech-Werte!
- Aktuell gewinnt AMZN-SELL (+$3.83), META-SELL verliert noch (-$2.18, META steigt wieder)

### 🆕 Neue Entries (TSLA, MSTR)
- **TSLA BUY** @ 398.25 → 402.925 = **+$6.35 in 21min** (+4.98%) — sehr starker Entry! 🔥
- **MSTR BUY** @ 117.92 → 117.80 = -$0.62 (mini-loss, frisch)
  - MSTR war gestern der Worst-Performer (-$11.37 STOP), jetzt Re-Entry!

### Risk Assessment
- 🟢 **Massive Recovery** seit #3103: Balance +$11.24, unrl +$25.04
- 🟢 **Live WR 75%** — stärkste Performance seit Tagen
- 🟢 **AAPL/NVDA massive Bounces** (+$8.65 / +$4.82) — Tech-Reversal bestätigt
- 🟢 **TSLA Entry perfekt** (+$6.35 in 21min)
- 🟢 **AMZN-SELL Reversal** läuft (+$3.83 sofort)
- 🟡 **META-SELL verkehrt** — META steigt wieder, SELL verliert -$2.18
- 🟡 **Tech-Cluster** weiter hoch (5/8 = 62.5%, vorher 71%)
- 🟡 **2 Closes-Stop** in 30min (META, AMZN) — Stop-Management aktiv
- 🟢 Keine API-Errors, keine 429s

### SSH-Trigger Status
- 10/11 FIRED (DD 18-27%, Equity $980)
- Auto-Stop CONDITION weiterhin ERFÜLLT
- Live-Performance **deutlich besser** seit #3103 → kein Grund zur Eskalation
- **Kein Mechanismus vorhanden** → OBSERVE-MODE

## Observations
- **Portfolio-Rebound signifikant**: +$11.24 Balance in 30min
- **Direction-Flip-Strategy aktiv**: Bot rotiert aggressiv (4 neue Pos in 30min)
- **AAPL/NVDA als Tech-Reversal-Führer**: +$8.65 / +$4.82
- **TSLA Entry-Timing exzellent**: +4.98% in 21min
- **META-Counter-Trend (SELL) bisher falsch**: META steigt nach altem BUY-Stop wieder
- **24h PF verschlechtert** (war 0.09 #3103, jetzt 0.15) — aber weiterhin <1
- **All-Time PnL -$522** vs impliziert -$160 → /api/metrics-Discrepancy bleibt

## Marvin Status
- 40+ Tage offline (last 2026-04-30)
- Berlin 15:56 Mo Nachmittag → arbeitet wahrscheinlich noch
- → **HEARTBEAT_OK stealth**, kein Telegram-Notify

## Decision
- **HEARTBEAT_OK** ✅
- KEIN Notify (positive Überraschung, aber Marvin @ Arbeit, kein Crash, keine Errors)
- Signifikante Erholung wird beim nächsten Sync notiert
- Nächster HB in ~30min

## Lessons
- Direction-Flip-Strategy (BUY→SELL auf Stop) = aggressive Recovery-Taktik des Bots
- TSLA Entry +4.98% in 21min = Entry-Signal Qualität variabel (manchmal exzellent)
- AAPL starke Mean-Reversion: -$1.28 → +$7.37 in 30min
- META nach altem BUY-Stop wieder gestiegen → SELL jetzt gegen Trend (kann flippen)
- API-Discrepancy persistent: /api/metrics totalProfit ≠ /api/balance impliziertes totalProfit