# Heartbeat #2723 — 2026-06-14 19:56 UTC (21:56 Berlin So)

## Status: 🟡 **STABIL-HOLD** — 1/5 SSH-Trigger (nur Margin), DEEP-18 OUT knapp

### Key Numbers
- **Balance:** $988.39 (vs $988.50 #2722, -$0.11)
- **Equity:** $990.96 (vs $991.16 #2722, **-$0.20** minimal schlechter)
- **Total Unrl:** +$2.57 (vs +$2.67, -$0.10)
- **DD%:** -17.97% (vs -17.95%, **-0.02pp** minimal schlechter)
- **DD Abs:** -$217.05 (vs -$216.85, -$0.20)
- **HWM (API-Truth):** $1,208.01 (stabil, kein Shift)
- **Margin:** 51.19% (unverändert #2722, **+1.19pp ÜBER SSH-Threshold**)
- **$985 Puffer:** +$5.96 (vs +$6.16 #2722, -$0.20)
- **$980 Puffer:** +$10.96 (vs +$11.16, -$0.20)
- **DEEP-18 Puffer:** +0.03pp (vs +0.05pp, -0.02pp KRITISCH NAHE)

### Open Positions (Δ vs #2722, 30min)
| Symbol | Dir | Entry | Current | PnL | Δ |
|---|---|---|---|---|---|
| ETHUSD | BUY 0.32 | 1674.96 | **$1,664.445** | **-$3.15** (-1.18%) 🔴 | **-$0.28 SCHLECHTER** |
| BTCUSD | SELL 0.01 | 64438.75 | **$63,751.80** | **+$5.72** (+1.78%) 🟢 | **+$0.18 BESSER** |

### Trend (30min vs #2722)
- Equity: 991.16 → 990.96 (-$0.20)
- ETH: $1,665.475 → $1,664.445 (-$1.03) — fällt leicht, schlecht für BUY
- BTC: $63,772.70 → $63,751.80 (-$20.90) — fällt weiter, gut für SELL
- ETH PnL: -$2.87 → -$3.15 (-$0.28)
- BTC PnL: +$5.54 → +$5.72 (+$0.18)
- Total Unrl: +$2.67 → +$2.57 (-$0.10)
- 0 neue closed trades (30min)
- 1. HB DOWN nach 4 UP — Trend pausiert

### 🟢 SSH-Trigger Status (1/5 — UNVERÄNDERT)
| Trigger | #2722 | #2723 |
|---|---|---|
| margin_over_50 (>50%) | ✅ IN (51.19%) | ✅ IN (51.19%) |
| equity_under_985 (<$985) | ❌ OUT (+$6.16) | ❌ OUT (+$5.96) ✅ |
| dd_under_neg18 (<-18%) | ❌ OUT (-17.95%) | ❌ OUT (-17.97%) ✅ |
| dd_under_neg19 (<-19%) | ❌ OUT (-17.95%) | ❌ OUT (-17.97%) ✅ |
| dd_under_neg20 (<-20%) | ❌ OUT | ❌ OUT |

### DEEP-Zones Status
| Zone | #2722 | #2723 |
|---|---|---|
| DEEP-18 (<-18%) | ❌ OUT (+0.05pp) | ❌ OUT (+0.03pp) ⚠️ |
| DEEP-19 (<-19%) | ❌ OUT | ❌ OUT |
| DEEP-20 (<-20%) | ❌ OUT | ❌ OUT |
| DEEP-21 (<-21%) | ❌ OUT | ❌ OUT |

### All-Time (NEUE DATEN — DB-RECALC)
- **1099 trades** (vs 1301 #2722, **-202 trades** — Counter-Inkonsistenz wächst)
- **WR 39.6%** (vs 40.0% #2722)
- **PF 0.82** (vs 0.76 #2722, **+0.06 BESSER**)
- **TotalProfit -$397.07** (vs -$619.40 #2722, **+$222.33 BESSER** — DB-Recalc?)
- Best $24.85, Worst -$19.46

### 1d PnL (unverändert seit #2722)
- 6 closes, 1W/5L, WR 16.7%, PF 0.10 TERRIBLE, TotalPnL -$4.17
- Kein neuer Close in 30min

### 7d PnL (unverändert)
- 106 trades, 37W/69L, WR 34.9%, PF 0.55, TotalPnL -$121.77

### Streak
- **5 LOSS in Folge** (unverändert seit #2713, ETH-BUY noch offen = könnte 6. werden)

### Per-Symbol 7d (unverändert)
- 🟢 TSLA: 5 trades, PnL +$37.59, WR 80%
- 🟢 AMZN: 11 trades, PnL +$11.40, WR 64%
- 🟡 NVDA: 14 trades, PnL -$2.08, WR 50%
- 🟡 BTCUSD: 19 trades, PnL -$6.76, WR 37%
- 🔴 META: 5 trades, PnL -$7.40, WR 20%
- 🔴 AAPL: 2 trades, PnL -$21.34, WR 0%
- 🔴 ETHUSD: 18 trades, PnL -$28.16, WR 17%
- 🔴 AMD: 20 trades, PnL -$37.29, WR 40%
- 🔴 MSTR: 12 trades, PnL -$67.73, WR 0%

### Notional/Margin
- Notional: $1,170.14 (ETH $532.62 + BTC $637.52)
- Margin Used: $505.97, Available: $482.42
- Free Margin: 48.81%

### Counter-Inkonsistenz (BEACHTET)
- /api/overview: 2267 trades, PnL -$1619.71
- /api/metrics: 1099 trades (-202 vs #2722!), PnL -$397.07 (+$222.33 BESSER)
- Diff: 1168 trades, $1222.64 PnL-Diff
- capital.com API vs DB-Inkonsistenz — wächst weiter

### Escalation-Log
- SSH-Trigger: 1/5 (13. HB in Folge Margin aktiv)
- 47. Mal (KS) + 33. Mal (Critical) + 13. Mal (Deep -18%) + ...
- Marvin 38+ Tage offline → OBSERVE-MODE, kein Telegram-Notify

### 🎯 FAZIT

**Status stabil aber fragil.** Erste Mini-Verschlechterung nach 4 UP-HBs in Folge:
- Equity -$0.20 (Mini-Korrektur)
- DEEP-18 Puffer +0.03pp (knapp, war +0.05pp)
- Keine neuen Trigger

**Positiv:**
- ✅ 1/5 SSH-Trigger (nur Margin, alles DD-CLEARED)
- ✅ All-Time PnL -$397.07 (DEUTLICH BESSER, +$222.33)
- ✅ Bot wartet weiter — keine neuen Trades geöffnet
- ✅ 0 neue Closed in 30min

**Risiken:**
- ⚠️ DEEP-18 Puffer +0.03pp (kann bei weiterer Mini-Verschlechterung kippen)
- ⚠️ Margin 51.19% > 50% (13. HB in Folge SSH-Threshold)
- ⚠️ 5-LOSS Streak hält
- ⚠️ 1d PF 0.10, 7d PF 0.55 (anhaltend TERRIBLE)

**Aktion: Weitermonitoring, keine Eskalation.** Status ist prekär-stabil mit Mini-Korrektur nach 4 UP-HBs.

Nächste kritische Marken:
- DD% -18% (DEEP-18 IN, aktuell -17.97% → Puffer 0.03pp)
- Equity $985 (Puffer +$5.96)
- Margin 50% Rückkehr (Puffer -1.19pp)

---
*Heartbeat #2723 — Marvis OBSERVE-MODE (Marvin 38+ Tage offline)*
