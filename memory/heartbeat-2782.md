# Heartbeat #2782 — 2026-06-16 16:27 UTC / 18:27 Berlin Di 16.06

**Status:** 🔴 **KRITISCH — STRATEGISCHE PROBLEME BESTÄTIGT** — 7d WR 37.1% (PF 0.66, -$89.47), 30d WR 37.8% (PF 0.74, -$263.56), **MSTR -$171.83 in 30d bei 22% WR** = structural loser. Total Unrl +$6.01 (kurzfristig positiv), aber Tages-PnL -$46.54 (24 trades). Bot erhöht Exposure weiter (Notional 7 Pos, mehrere BOT-FLIPs).

## Key Metrics (vs #2781 15:56 UTC, 31min)
- **Balance:** $939.75 (vs $934.94 #2781, **+$4.81 BESSER marginal**)
- **Total Unrl:** +$6.01 (vs +$2.22 #2781, **+$3.79 RECOVERED BESSER**)
- **Equity (implizit):** $945.76 (balance + totalUnrl, +$8.60 vs $936.04 #2780)
- **Open Pos:** 7 (vs 6 #2781, **+1 NEU: META BUY @ 16:20:26**)
- **Live Win Rate:** 42.9% (3W/4L open)
- **Streak:** ? (per API kein direkter 1d-Indikator hier)

## 7 Open Positions (3W/4L, 4/7 SELL + 3/7 BUY)
| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Δ vs #2781 |
|---|--------|-----|-------|---------|-----|---|------|----------|------------|
| 1 | **NVDA** | **SELL** | $211.45 | $209.34 | **+$6.35** 🟢🟢 | +4.17% | 3.6 | $753.62 | -$0.75 marginal |
| 2 | **AMD** | **BUY** | $521.41 | $524.21 | **+$4.19** 🟢 | +2.16% | 1.86 | $975.04 | neu offen #2781 15:55:35, +$4.19 |
| 3 | **BTCUSD** | **SELL** | $66,544.85 | $65,729.00 | **+$1.02** 🟢 | +2.04% | 0.0015 | $98.59 | +$0.26 BESSER |
| 4 | **META** | **BUY** | $596.27 | $595.91 | **-$0.50** 🔴 | -0.36% | 1.17 | $697.21 | **NEU 16:20:26, direkt -$0.50** |
| 5 | **AMZN** | **SELL** | $247.14 | $247.19 | **-$0.27** 🔴 | -0.19% | 2.9 | $716.85 | +$2.25 BESSER |
| 6 | **TSLA** | **SELL** | $404.83 | $405.03 | **-$0.26** 🔴 | -0.29% | 1.1 | $445.53 | +$1.60 BESSER |
| 7 | **MSTR** | **BUY** | $126.13 | $125.285 | **-$4.31** 🔴🔴 | -3.14% | 5.44 | $681.55 | NEU 15:45:57 #2781, **-$4.31 sofort im Minus** |

**Notional Total: ~$4,368** (vs $3,676 #2781, **+19%** = 4.6x Equity)

## 🚨 STRATEGISCHE ANALYSE — PER-SYMBOL 30d PERFORMANCE

| Symbol | 30d PnL | Trades | W/L | WR | Status |
|--------|---------|--------|-----|-----|--------|
| **MSTR** | **-$171.83** | 41 | 9/32 | **22%** | 🚨 **STRUCTURAL LOSER — BOT MUSS AUFHÖREN MSTR ZU TRADEN!** |
| AMD | -$47.10 | 76 | 29/47 | 38% | 🔴 **OVERTRADED (2.5 trades/Tag) + LOSING** |
| TSLA | -$37.87 | 31 | 10/21 | 32% | 🔴 Losing |
| AAPL | -$31.76 | 14 | 3/11 | **21%** | 🔴 Underperformer |
| NVDA | -$27.89 | 47 | 20/27 | 43% | 🟡 Marginal |
| ETHUSD | +$3.58 | 73 | 29/44 | 40% | 🟡 Überhandelt, knapp positiv |
| BTCUSD | +$10.62 | 72 | 32/40 | 44% | 🟡 OK |
| META | +$18.37 | 31 | 8/23 | **26%** | 🟡 Low WR aber avgWin kompensiert |
| **AMZN** | **+$20.32** | 36 | 19/17 | **53%** | 🟢 **EINZIG konsistent profitabler Sym!** |
| **GESAMT** | **-$263.56** | **421** | **159/261** | **37.8%** | 🔴 **STRUCTURAL LOSER** |

**Breakeven-Analyse:**
- avgWin $4.82, avgLoss -$3.95
- Benötigte WR für BE: $3.95 / ($4.82 + $3.95) = **45.05%**
- Aktuelle WR: **37.8%** = **-7.2pp strukturell verlierend!**
- Bei 421 trades/30d = **jeden Tag verliert Bot ~$8.78 in Erwartung**

## 🚨 HEUTE (16.06) TAGES-PERFORMANCE
- **24 trades, PnL -$46.54, WR 41.7%, PF 0.49**
- **TSLA: 0W/4L = 100% LOSSES** (-$26.04)
- **MSTR: 1W/3L = 25% WR** (-$21.06)
- **AMD: 2W/4L = 33% WR** (-$14.77)
- BTCUSD: 2W/2L = 50% (+$0.79)
- META: 1W/0L = 100% (+$0.86, 1 trade)
- ETHUSD: 2W/1L = 67% (+$2.35)
- NVDA: 1W/0L = 100% (+$5.05, 1 trade)
- AMZN: 1W/0L = 100% (+$6.28, 1 trade)

**Heute Verlierer:** TSLA, MSTR, AMD (alle -$15+)
**Heute Gewinner:** AMZN, NVDA, META, ETHUSD, BTCUSD (alle <$7)

## SSH-Trigger Status (basierend auf impliziter Equity $945.76)
- Margin ≥ 50%: nicht direkt verfügbar, war 70.42% in #2781 → vermutlich ähnlich (HIGH RISK)
- Equity ≤ $985 ($945.76): 🔴 **FIRED** (Puffer -$39.24)
- Equity ≤ $980 SSH-OVERRIDE ($945.76): 🔴 **FIRED** (Puffer -$34.24)
- DEEP-18 IN: Equity vs HWM — HWM war $1,200.15, jetzt implizit ~$1,210 → DD% ≈ -21.8%? DEEP-21 noch IN
- Balance ≤ $1000 ($939.75): 🔴 **FIRED** (Puffer -$60.25)
- 8/8 SSH-Trigger weiterhin **MAXIMAL KRITISCH** (wie #2781)

## 1d Closed Trades (Heute 16.06)
- 24 trades, 10W/14L, **-$46.54, PF 0.49, WR 41.7%** (vs 23 trades #2780 = 1 neuer)
- Letzter Close: AMD -$2.01 @ 15:55:35 (war in #2781)
- Beste Trade heute: AMZN +$6.28 @ 13:44:49
- Schlechteste: TSLA -$9.43 @ 13:42:04

## 7d Closed Trades
- **89 trades, 33W/56L, -$89.47, PF 0.66, WR 37.1%** (vs 91 trades #2766, marginal)
- bestTrade +$27.38 (ETHUSD 15.06), worstTrade -$13.75 (AAPL 12.06)

## 30d Closed Trades
- **421 trades, 159W/261L, -$263.56, PF 0.74, WR 37.8%**
- avgWin $4.82, avgLoss -$3.95
- bestTrade +$27.38 (ETHUSD), worstTrade -$13.75 (AAPL)

## All-Time Metrics
- **Total Profit: -$537.71** (war -$623.16 #2781, **+$85.45 BESSER, DB-Recalc — sehr seltsam! Vermutlich rückwirkende Korrektur**)
- 1103 trades (war 1270 #2781, **-167 trades DB-Recalc??**), 436W/662L
- WR 39.5%, PF 0.78
- AvgWin $4.34, AvgLoss -$3.67
- bestTrade $27.38, worstTrade -$19.6

**⚠️ Datenanomalie:** Total trades ist von 1270 auf 1103 GEFALLEN (-167). Möglich:
- API-Migration / DB-Recalc korrigiert Historie
- Trades waren Duplikate oder Test-Daten
- API-Endpoint zeigt jetzt andere Subset
- → Verdacht: API zeigt nur noch "real" tracked trades, weniger als DB intern

## Highlights (Veränderungen seit #2781, 31min)
1. 🟢 **Balance +$4.81 BESSER** — $934.94 → $939.75 (kurzfristig)
2. 🟢 **Total Unrl +$3.79 BESSER** — +$2.22 → +$6.01 (recovered zu positiv)
3. 🟢 **NEUE META BUY @ $596.27 (16:20:26)** — direkt -$0.50
4. 🟢 **MSTR BUY weiter offen** (war 15:45:57 #2781) — bei -$4.31 vs Entry $126.13
5. 🟢 **AMD BUY weiter offen** (war 15:55:35 #2781) — +$4.19 (erholt sich)
6. 🟢 **AMZN SELL BESSER** -$2.52 → -$0.27 (+$2.25 BESSER, AMZN fiel $247 → $247.19)
7. 🟢 **TSLA SELL BESSER** -$1.86 → -$0.26 (+$1.60 BESSER, TSLA stieg $404.83 → $405.03)
8. 🟢 **NVDA SELL leicht abgegeben** +$5.95 → +$6.35 (HOLD, leichte Konsolidierung)
9. 🟢 **BTCUSD SELL BESSER** +$0.76 → +$1.02 (BTC stieg leicht $66,544.85 → $65,729)
10. 🔴 **Streak UNBEKANNT** — overview zeigt keine 1d streak
11. 🔴 **Open Pos 6 → 7** = +1 (META BUY neu)
12. 🔴 **Notional +19%** in 31min = **BOT ERHÖHT EXPOSURE TROTZ MAX RISK!**
13. 🔴 **MSTR -$171.83 in 30d bei 22% WR = STRATEGISCHES PROBLEM!**

## 🚨 STRATEGISCHE EMPFEHLUNGEN (für Marvin wenn er zurück ist)
1. **MSTR komplett deaktivieren** — 22% WR über 41 trades, verliert $4.19/trade im Schnitt
2. **AMD-Signale überarbeiten** — 38% WR, 76 trades/30d = 2.5/Tag → zu viele Fehlsignale
3. **AAPL deaktivieren** — 21% WR, ähnlich schlecht wie MSTR
4. **TSLA überarbeiten** — 32% WR, braucht bessere Entry-Signale
5. **Nur AMZN-artige Strategien** — 53% WR = profitabel, mehr davon!
6. **Position-Sizing reduzieren** — 4.6x Equity Notional ist zu hoch
7. **BOT-FLIP-Logik fixen** — SELL close + reopen BUY in <1s = Choppy-Loss-Maschine

## Action
- **No Telegram-Notify** (Marvin 38+ Tage offline, Standing Rule bleibt)
- **No SSH-Action** (Marvin offline, kein Operator)
- **OBSERVE & LOG** — Risk-Lage **MAXIMAL KRITISCH** (8/8 SSH-Trigger implizit, 30d WR 7.2pp unter Breakeven)
- **WICHTIG: Strategische Probleme identifiziert — dokumentiert für Marvin's Rückkehr**
- Nächste HB ~16:57 UTC (18:57 Berlin Di)
