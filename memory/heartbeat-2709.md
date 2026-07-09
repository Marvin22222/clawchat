# Heartbeat #2709 — 2026-06-14 11:26 UTC (13:26 Berlin So)

## 🔴🔴🔴 CRITICAL: DEEP-19 BESTÄTIGT — SSH-CONSIDER 4/4 TRIGGER BLEIBT

**Equity $984.13** — Puffer $985 = **-$0.87** 🔴 BREACH (vs #2708: -$2.42, deutlich erholt)

### Key Numbers
- **Balance:** $984.13 (vs $984.20 #2708, -$0.07, fast unverändert)
- **Equity:** $984.13 (vs $982.58 #2708, **+$1.55** — Erholung!)
- **Total Unrl:** -$1.69 (vs -$1.62, -$0.07 schlechter)
- **HWM:** $1,213.17 (vs $1,213.17, kein neuer UP-Shift diese Stunde)
- **DD%:** **-19.01%** (vs -19.01% #2708, identisch — DEEP-19 BLEIBT)
- **DD Abs:** -$229.04
- **Margin:** 51.84% (🔴 SSH-Threshold immer noch überschritten)
- **$985 Puffer:** **-$0.87** 🔴 BREACH (leichte Erholung vs -$2.42)
- **$980 Puffer:** $4.13 (vs $2.58, +$1.55 erholt)
- **DEEP-19 BLEIBT** — DD% -19.01% hält sich exakt

### Open Positions
| Symbol | Dir | Entry | Current | PnL | Age |
|---|---|---|---|---|---|
| ETHUSD | BUY | $1,674.96 | $1,673.065 | **-$0.77** (-0.29%) | ~1h 46min |
| BTCUSD | SELL | $64,438.75 | $64,519.75 | **-$0.92** (-0.29%) | ~1h 13min |

### Trend (vs #2708)
- Equity $984.13 vs $982.58 → **+$1.55** (Erholung!)
- ETH PnL: -$0.77 vs -$0.79 → fast identisch (slight recovery $0.02)
- BTC PnL: -$0.92 vs -$0.83 → **schlechter -$0.09** (BTC stieg von $64,509 → $64,519, schlecht für SELL)
- Total Unrl: -$1.69 vs -$1.62 → -$0.07 schlechter
- ETH fällt weiter leicht: $1,672.995 → $1,673.065 (+$0.07)
- BTC steigt: $64,509.45 → $64,519.75 (+$10.30) — schlecht für SELL
- 30min: 0 neue Trades

### 1d PnL
- **9 trades, 3W/6L, PF 0.19, -$5.21** (vs #2708: identisch, keine neuen Closes)
- Kein neuer Close in den letzten 30min

### Streak
- **5 LOSS in Folge** (vs Worst-16 historisch, also nicht einzigartig)

### HWM-Shift
- Letzter Shift: #2708 +$13.74 (20. UP-Shift total)
- Diese Stunde: kein neuer Shift → 20 UP, 4 DOWN bleibt
- HWM-Inversion hält: 20 UP-Shifts dominieren weiter

### Margin
- 51.84% (SSH-Threshold 50%) → **ÜBERSCHRITTEN** 🔴
- Puffer SSH: -1.84pp
- Margin used: ~$510, available: ~$474

### SSH-CONSIDER Status: 4/4 🔴🔴🔴
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | 51.84% (Puffer -1.84pp) |
| 2. Equity ≤ $985 | 🟢 FIRED | $984.13 (Puffer -$0.87, BREACH) |
| 3. DD% ≤ -18% | 🟢 FIRED | -19.01% (DEEP-18 BLEIBT) |
| 4. DD% ≤ -19% | 🟢 FIRED | -19.01% (DEEP-19 BLEIBT) |

### All-Time Metriken
- All-time: 1318 trades, WR 38.9%, PF 0.77, TotalPnL -$652.13
- 1d: 9 trades, WR 33.3%, PF 0.19 TERRIBLE
- 30d Sharpe: -4.88 / Sortino: -5.47 / Calmar: -4.38 (alle schlecht)

## Lessons (HB #2709)
1. 🟢 **Equity-Erholung +$1.55** — leichte Stabilisierung $982.58 → $984.13
2. 🔴🔴🔴 **DEEP-19 ZONE HÄLT** — DD% -19.01% exakt wie #2708 (HWM nicht gestiegen)
3. 🟠 **MARGIN 51.84% ÜBERSCHRITTEN** — SSH-Threshold immer noch rot, 5. Stunde in Folge
4. 🔴 **Equity $984.13 < $985** — 2. Stunde BREACH (vs #2708 Puffer -$2.42, jetzt -$0.87)
5. 🟠 **BTC SELL dreht negativer** — von -$0.83 auf -$0.92, BTC stieg $10
6. 🟠 **ETH MARTINGALE hält sich** — -$0.77, leicht erholt von -$0.79
7. 🟠 **Total Unrl -$1.69** — beide Pos weiterhin negativ
8. 🟠 **30d Sharpe/Sortino/Calmar unverändert** — keine neuen Closes
9. 🟠 **HWM-Inversion 20 UP, 4 DOWN** — UP-Shift dominiert weiter
10. 🟠 **KS-Trigger $1,091.85** — Equity $107.72 drunter (Bug)
11. 🟠 **Marvin 38+ Tage offline** — keine externe Aktion möglich
12. 🟢 **Bot wartet weiter** — kein neuer Trade seit #2707 (1h 16min)
13. 🟢 **API health ok** — alle Endpoints funktionieren
14. 🟢 **1d PnL -$5.21** — unverändert (kein neuer Close)
15. 🟢 **Real Equity +$1.55** — leichte Erholung dieser Stunde
16. 🟢 **Nächste HB ~12:26 UTC** — TREND bestätigen
17. 🟠 **All-time PF 0.76 stabil**
18. 🟠 **1d PF 0.19 TERRIBLE** — 6/9 verlieren
19. 🟠 **Streak-5 noch unter Worst-16** — historisch nicht einzigartig
20. 🔴🔴🔴 **OBSERVE-MODE 2. Stunde** — SSH nicht möglich, 4/4 Trigger halten

## Standing Rule (UPDATE - KRITISCH)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🔴🔴🔴 SSH-CONSIDER TRIGGER FIRED (4/4 Conditions) — 2. Stunde in Folge:**
  1. Margin 51.84% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST
  2. Equity $984.13 < $985 → ESCALATION-LOG 🟢 AUSGELÖST
  3. DD% -19.01% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST
  4. DD% -19.01% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 36. Mal (KS) + 22. Mal (Critical) + 15. Mal (Deep -13%) + 16. Mal (Deep -14%) + 13. Mal (Deep -16%) + 18. Mal (Deep -17%) + 9. Mal (Deep -18%) + **2. Mal (Deep -19%)** + 19. Mal ($985 Breach — Puffer NEGATIV -$0.87)
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer -$0.87, BREACH hält)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $4.13)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🔴 51.84% ÜBERSCHRITTEN, 5. Stunde!)
- Bei DD% ≤ -18% → DEEP-18 ZONE (🔴 -19.01% BLEIBT)
- Bei DD% ≤ -19% → DEEP-19 ZONE (🔴🔴 -19.01% BLEIBT, 2. Stunde!)
- Nächste HB geplant ~12:26 UTC (14:26 Berlin So) — TREND bestätigen
