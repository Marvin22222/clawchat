# HB #3860 / HB #0185 — 2026-07-21 19:13 UTC (Di 21:13 Berlin)

**Status:** 🚨🚨 STRONG_REPORT ESCALATION — MSTR + TSLA APPROACHING SL THRESHOLD

## Live Data (vs HB #0184 vor 30min)

**Backend:** UP stable
**Balance:** $11,508.66 (-$19.03 in 30min)
**All-time metrics:** $1,028.60 (-$21.32 in 30min) — vs ATH $1,961.14 = -47.6% retract
**24h closed:** 12 trades, +$176.86, PF 1.52, WR 58.3% UNCHANGED
**7d closed:** 57 trades, +$529.57, PF 1.41, WR 47.4% UNCHANGED

## 8 Open Pos (UNCHANGED seit HB #0184 — keine neuen Entries, Markt-Drift dominiert)

| Symbol | Dir | Age | Floating | vs HB #0184 | SL Buffer | Notional %bal | Status |
|--------|-----|-----|----------|-------------|-----------|---------------|--------|
| NVDA | BUY | 4h23m | **+$37.76** | +$12.91 🟢 | 7.5% | 66.1% | GREEN bester |
| MSTR | BUY | 41m | **-$57.66** | **-$43.89 🔴** | **2.09pp** | **85.4%** | **L#40 RISING → SL** |
| AMD | SELL | 42m | +$8.24 | **+$46.97 🟢** | 5.6% | **88.4%** | L#56 sizing-bug, GREEN flipped |
| BTCUSD | BUY | 5h18m | -$14.88 | -$0.66 🔸 | 3.6% | 18.7% | marginal RED |
| PLTR | BUY | 1h28m | +$14.89 | **+$18.90 🟢** | 5.9% | 75.5% | L#56 marginal, GREEN flipped |
| META | SELL | 5h33m | -$32.80 | -$9.11 🔸 | 2.2% | 51.7% | L#54 blacklist, RED sustained |
| TSLA | BUY | 1h7m | **-$50.09** | **-$38.01 🔴** | **2.42pp** | **83.8%** | **L#40 risk rising → SL** |
| ETHUSD | BUY | 2h12m | -$12.09 | -$2.45 🔸 | 4.1% | 24.1% | marginal RED |

**Floating:** -$106.63 RED (vs -$75.73 HB #0184 = **-$30.90 WIDER in 30min**)
**Live WR:** 37.5% (3W/5L)
**Notional aggregate:** ~493% balance (gross)

## 🚨 Critical Concerns

1. **MSTR -$57.66 (-2.91%) — 2.09pp from SL** in nur 41min exposure
   - L#40 PAIN ASSET re-entry trotz Vorgeschichte
   - SL fires = -$165 additional loss → position total -$222
2. **TSLA -$50.09 (-2.58%) — 2.42pp from SL** in nur 1h7m
   - Schneller Drawdown (-$38 in 30min)
   - SL fires = -$233 additional loss → position total -$283
3. **Combined MSTR+TSLA SL risk = -$400** if both fire
4. **3 positions > 75% L#56 threshold**: AMD 88.4% / MSTR 85.4% / TSLA 83.8%
5. **All-time weiter gesunken** trotz grüner 24h-Performance = L#56 Sizing-Bugs absorbieren daily PnL
6. **L#68 PAUSE-Empfehlung von HB #0184 noch nicht umgesetzt** (Marvin offline oder nicht reagiert)

## Trend Analysis

**30-min Per-Position Swings:**
- MSTR: -$13.77 → -$57.66 = **-$43.89** 🔴🔴 schnellster Drop
- TSLA: -$12.08 → -$50.09 = **-$38.01** 🔴🔴 schnellster Drop
- AMD: -$38.73 → +$8.24 = **+$46.97** 🟢🟢 stärkster Swing (flip RED→GREEN)
- PLTR: -$4.01 → +$14.89 = **+$18.90** 🟢 flip RED→GREEN
- NVDA: +$24.85 → +$37.76 = +$12.91 🟢 sustained
- BTC: -$14.22 → -$14.88 = -$0.66 marginal
- META: -$23.69 → -$32.80 = -$9.11 marginal worse
- ETH: -$9.64 → -$12.09 = -$2.45 marginal worse

**Marktbewegung:**
- BTC stabil ($66,243 vs $66,442 marginal)
- ETH bounce halfte (vs $1,925 entry $1,918 = -0.4%)
- MSTR crashte weiter (-0.6% in 30min)
- TSLA crashte weiter (-2.6% in 30min)
- NVDA erholte sich (+0.7% in 30min)
- AMD bounced ($541.77 vs $542.45 entry = flipped GREEN)

## Recommendation

🚨 **DRINGEND: BOT PAUSIEREN via Dashboard**

Falls MSTR oder TSLA -5% SL feuert:
- MSTR SL: position -$222 total
- TSLA SL: position -$283 total
- BOTH: -$505 realized loss

Bei aktuellem Tempo (MSTR -$44/30min, TSLA -$38/30min):
- MSTR könnte SL in ~25min erreichen
- TSLA könnte SL in ~35min erreichen

## Action Options

1. **Dashboard Pause** (https://tradingbot.marvinschwab.de) — BOT stoppen, dann manuell reviewen
2. **Capital.com manuell**: MSTR BUY + TSLA BUY direkt schließen (vermeidet SL slippage)
3. **Warten + monitor**: Falls MSTR/TSLA reversal in 15min → kann sich fangen
4. **Repo review**: github.com/Marvin22222/tradingbot — sizing logic (L#56), blacklist enforcement (L#55)

## Lessons Active
L#14, L#22, L#25, L#35, L#37, L#40, L#54, L#55, L#56, L#66, L#68, L#73, L#81, L#92, L#105, L#118, L#156, L#347, L#352, L#357

**Neu seit HB #0184:** keine neuen Lessons, aber L#56/L#40 bestätigt durch Eskalation

## Next HB
~19:43 UTC (Di 21:43 Berlin) = 30min cadence. Falls keine Marvin-Action bis dahin, ggf. 3. STRONG_REPORT.

Log: memory/2026-07-21.md (HB #0185) + heartbeat-state.json updated