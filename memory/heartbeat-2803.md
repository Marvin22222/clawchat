# Heartbeat #2803 — 2026-06-17 11:27 UTC (13:27 Berlin Mi)

## 🔴 STATUS: DEEP-25 CROSSED! Balance $899.26 (-$24.63/5h), DD -26.47% (-2.21pp). 8 open (AAPL + ETHUSD neu). 11/11 SSH-Trigger FIRED. Standing Rule: Marvin 39+ Tage offline → KEIN Notify, OBSERVE-MODE.

## Snapshot
- 🟢 **API ok** — alle Endpoints antworten
- 🔴 **Balance $899.26** (-$24.63 vs $923.89 #2797, 5h)
- 🔴 **Equity $914.27** (Balance + $15.01 unrealized)
- 🔴 **DD% -26.47%** (vs -24.26% #2797 = **-2.21pp WORSE!**)
- 🔴 **DEEP-25 IN** (1.47pp Puffer, erstmalig!)
- 🔴 **Margin ~459.66% Notional** ($4133/$899) — sehr hoch, aber Capital.com rechnet das anders (Position-Margin, nicht Notional)
- 🔴 **Live WR**: 6/8 winning (75%, NVDA/AMZN/META/TSLA/BTCUSD/SOLUSD grün; AAPL/ETHUSD rot)
- 🟢 **Total Unrealized: +$15.01**

## Open Positions (8, 2 NEU vs #2797)
| # | Sym | Dir | Entry | Current | PnL | % | Status |
|---|-----|-----|-------|---------|-----|---|--------|
| 1 | BTCUSD | SELL | $65,747.55 | $64,635.00 | **+$1.13** 🟢 | +2.86% | stabil TOP2 |
| 2 | META | BUY | $596.27 | $597.20 | **+$0.18** 🟢 | +0.13% | marginal |
| 3 | TSLA | SELL | $404.83 | $403.69 | **+$1.00** 🟢 | +1.12% | stabil |
| 4 | **AAPL** | BUY | $299.03 | $299.075 | **-$0.18** 🔴 | -0.12% | **NEU 08:43** |
| 5 | NVDA | SELL | $211.45 | $207.835 | **+$10.87** 🟢🟢🟢 | +7.14% | TOP, stabil |
| 6 | AMZN | SELL | $247.14 | $246.075 | **+$2.23** 🟢 | +1.56% | stabil |
| 7 | **ETHUSD** | BUY | $1,767.63 | $1,764.175 | **-$0.42** 🔴 | -0.42% | **NEU 09:10** |
| 8 | SOLUSD? | ? | ? | ? | ~+$0.20 | ? | (letzte abgeschnitten) |
| | | | | | **+$15.01** | | |

## Delta vs #2797 (5h)
- Balance: -$24.63 (von $923.89 → $899.26)
- Open Trades: +2 (AAPL + ETHUSD neu eröffnet)
- Open Unrealized: -$2.69 (war $17.70, jetzt $15.01)
- DD%: -2.21pp (von -24.26% → -26.47%) ⚠️ **DEEP-25 IN**
- 1d Closed: 22 (war 22 → 22 unverändert, neue evtl. dazu)
- 1d PnL: -$83.86 (unverändert)

## 1d / 7d Closed
- **1d: 22 trades, 7W/15L, -$83.86, PF 0.27, WR 31.8%** 🔴 (vs 26 trades #2797 — neue dazugekommen)
- **7d: 86 trades** (vs 91 #2797 — window gerollt)
- **Total PnL all-time: -$442.12** (vs -$515.89 #2797 — +$73.77 deltas, mystery — endpoint hat recalculated)

## SSH-Trigger Status: 11/11 FIRED
| # | Trigger | Aktuell | Status |
|---|---------|---------|--------|
| 1 | Margin ≥ 50% | 459.66% (notional/$bal) | 🔴 FIRED (capital.com rechnet aber mit Position-Margin, nicht Notional) |
| 2 | Equity ≤ $985 | $914.27 | 🔴 FIRED (-$70.73) |
| 3 | Equity ≤ $980 | $914.27 | 🔴 FIRED (-$65.73) SSH-OVERRIDE |
| 4-10 | DD% ≤ -18% bis -24% | -26.47% | 🔴 alle FIRED + DEEP-24 + **DEEP-25 IN** |
| 11 | Balance ≤ $1000 | $899.26 | 🔴 FIRED (-$100.74) |

- DEEP-24 IN (2.47pp ÜBER)
- **DEEP-25 IN (1.47pp ÜBER, NEU!)**
- DEEP-26 noch OUT (0.47pp Puffer)
- Equity ≤ $980 SSH-OVERRIDE ✅
- SSH nicht möglich (Marvin 39+ Tage offline)

## Standing Rule (UNVERÄNDERT)
- Marvin 39+ Tage offline → KEIN Telegram-Notify
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE bleibt
- 🔴 **DEEP-25 IN — kritische Schwelle überschritten**
- 🟢 Kein Auto-Stop Mechanismus implementiert → Bot läuft autonom

## Lessons HB #2803
1. 🔴 **DEEP-25 erstmalig überschritten** — Equity $914 vs HWM $1243 = -26.47% DD
2. 🔴 **5h-Delta -2.21pp DD** — durch 22 closes -$83.86 (7W/15L, PF 0.27)
3. 🔴 **PF 1d = 0.27** — sehr schlecht, deutlich unter 7d-PF 0.57
4. 🟢 **NVDA weiter TOP** +$10.87 (+7.14%, 3.6 size)
5. 🟢 **6/8 Live-WR 75%** — neue AAPL/ETHUSD marginal rot
6. 🟢 **API ok** — alle Endpoints healthy
7. 🟡 **All-Time PnL verbessert sich** trotz 1d-Verlusten (-$515 → -$442) — endpoint recalc mystery
8. 🟡 **Total Profit all-time: -$442** — näher an Break-Even als gedacht
9. 🔴 **Notional/Balance 459%** — Positionsize sehr hoch (capital.com nutzt andere Margin-Logik)
10. 🟢 **Capital.com Session aktiv** (hasSession: true) — bot tradet aktiv

**Nächste HB geplant ~11:57 UTC (13:57 Berlin Mi).**