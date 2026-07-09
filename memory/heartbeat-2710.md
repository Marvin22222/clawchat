# Heartbeat #2710 — 2026-06-14 11:56 UTC (13:56 Berlin So)

## 🔴🔴🔴 CRITICAL: DEEP-19 HÄLT — SSH-CONSIDER 4/4 TRIGGER BLEIBT

**Equity $984.00** — Puffer $985 = **-$1.00** 🔴 BREACH (vs #2709: -$0.87, leicht verschlechtert)

### Key Numbers
- **Balance:** $984.00 (vs $984.13 #2709, -$0.13)
- **Equity:** $984.00 (vs $984.13 #2709, -$0.13, leichte Verschlechterung)
- **Total Unrl:** -$1.83 (vs -$1.69, -$0.14 schlechter)
- **HWM:** $1,213.17 (vs $1,213.17, kein neuer UP-Shift diese 30min)
- **DD%:** **-19.02%** (vs -19.01% #2709, marginal schlechter — DEEP-19 BLEIBT)
- **DD Abs:** -$229.17
- **Margin:** ~52% (🔴 SSH-Threshold 50% weiterhin überschritten)
- **$985 Puffer:** **-$1.00** 🔴 BREACH (vs -$0.87, verschlechtert -$0.13)
- **$980 Puffer:** $4.00 (vs $4.13, -$0.13)
- **DEEP-19 ZONE HÄLT** — DD% -19.02% (vs -19.01% #2709, marginal tiefer)

### Open Positions
| Symbol | Dir | Entry | Current | PnL | Age |
|---|---|---|---|---|---|
| ETHUSD | BUY | $1,674.96 | $1,673.925 | **-$0.53** (-0.20%) | ~2h 16min |
| BTCUSD | SELL | $64,438.75 | $64,563.60 | **-$1.30** (-0.40%) | ~1h 43min |

### Trend (vs #2709, 30min)
- Equity $984.00 vs $984.13 → **-$0.13** (leicht schlechter)
- ETH PnL: -$0.53 vs -$0.77 → **+$0.24 besser** (ETH erholte sich leicht)
- BTC PnL: -$1.30 vs -$0.92 → **-$0.38 schlechter** (BTC stieg weiter, schlecht für SELL)
- Total Unrl: -$1.83 vs -$1.69 → -$0.14 schlechter
- ETH stieg: $1,673.065 → $1,673.925 (+$0.86)
- BTC stieg: $64,519.75 → $64,563.60 (+$43.85) — deutlich, schlecht für SELL
- Kein neuer Trade in den letzten 30min (1h 46min seit letztem Open)

### 1d PnL (seit Mitternacht)
- 8 closes, 2W/6L, WR 25%, PF 0.08 TERRIBLE, TotalPnL -$5.92
- (vs #2709: 9 trades 3W/6L PF 0.19 — eine wurde aus den 1d rausgenommen, evtl. fehl-Datierung)
- 30min: 0 neue Closes

### Streak
- **5 LOSS in Folge** (vs Worst-16 historisch, also nicht einzigartig)

### HWM-Shift
- Letzter Shift: #2708 +$13.74 (20. UP-Shift total)
- Diese 30min: kein neuer Shift → 20 UP, 4 DOWN bleibt
- HWM-Inversion hält: 20 UP-Shifts dominieren weiter

### SSH-CONSIDER Status: 4/4 🔴🔴🔴
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | ~52% (Puffer -2pp) |
| 2. Equity ≤ $985 | 🟢 FIRED | $984.00 (Puffer -$1.00, BREACH) |
| 3. DD% ≤ -18% | 🟢 FIRED | -19.02% (DEEP-18 BLEIBT) |
| 4. DD% ≤ -19% | 🟢 FIRED | -19.02% (DEEP-19 HÄLT, 3. Stunde) |

### All-Time Metriken
- All-time: 1307 trades, WR 38.8%, PF 0.75, TotalProfit -$686.62, Current Balance $983.97
- 1d: 8 trades, WR 25%, PF 0.08 TERRIBLE, -$5.92
- 30d Sharpe: vermutlich unverändert (keine neuen Closes)

## Lessons (HB #2710)
1. 🟠 **ETH erholt +$0.24** — von -$0.77 auf -$0.53 (ETH stieg $0.86)
2. 🔴 **BTC SELL deutlich schlechter -$0.38** — BTC stieg $43.85, SELL rächt sich
3. 🟠 **Equity -$0.13 schlechter** — $984.13 → $984.00, BREACH hält
4. 🔴🔴🔴 **DEEP-19 ZONE 3. STUNDE** — DD% -19.02% marginal schlechter
5. 🟠 **MARGIN ~52% ÜBERSCHRITTEN** — SSH-Threshold immer noch rot
6. 🔴 **Equity $984.00 < $985** — 3. Stunde BREACH (vs #2709 -$0.87, jetzt -$1.00)
7. 🟠 **Total Unrl -$1.83** — beide Pos weiterhin negativ, BTC dominiert Verlust
8. 🟠 **30min kein neuer Close** — letzte 1h 16min keine Aktivität
9. 🟠 **HWM-Inversion 20 UP, 4 DOWN** — UP-Shift dominiert weiter
10. 🟠 **KS-Trigger $1,091.85** — Equity $107.85 drunter (Bug)
11. 🟠 **Marvin 38+ Tage offline** — keine externe Aktion möglich
12. 🟢 **Bot wartet weiter** — kein neuer Trade seit #2707 (1h 46min)
13. 🟢 **API health ok** — alle Endpoints funktionieren
14. 🟢 **1d PnL -$5.92** — minimal schlechter
15. 🟢 **ETH MARTINGALE 0.32 hält sich** — Erholung bemerkbar
16. 🟢 **Nächste HB ~12:26 UTC** — TREND bestätigen

## Standing Rule (UPDATE - KRITISCH)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🔴🔴🔴 SSH-CONSIDER TRIGGER FIRED (4/4 Conditions) — 3. Stunde in Folge:**
  1. Margin ~52% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST
  2. Equity $984.00 < $985 → ESCALATION-LOG 🟢 AUSGELÖST
  3. DD% -19.02% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST (3. Stunde!)
  4. DD% -19.02% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 37. Mal (KS) + 23. Mal (Critical) + 15. Mal (Deep -13%) + 16. Mal (Deep -14%) + 13. Mal (Deep -16%) + 18. Mal (Deep -17%) + 9. Mal (Deep -18%) + **3. Mal (Deep -19%)** + 20. Mal ($985 Breach — Puffer -$1.00)
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer -$1.00, BREACH hält 3. Stunde)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $4.00)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🔴 ~52% ÜBERSCHRITTEN, 6. Stunde!)
- Bei DD% ≤ -18% → DEEP-18 ZONE (🔴 -19.02% BLEIBT)
- Bei DD% ≤ -19% → DEEP-19 ZONE (🔴🔴 -19.02% BLEIBT, 3. Stunde!)
- Nächste HB geplant ~12:26 UTC (14:26 Berlin So) — TREND bestätigen
