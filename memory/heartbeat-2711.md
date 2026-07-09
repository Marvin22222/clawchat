# Heartbeat #2711 — 2026-06-14 12:26 UTC (14:26 Berlin So)

## 🔴🔴🔴 CRITICAL: DEEP-19 ZONE HÄLT — SSH-CONSIDER 4/4 TRIGGER (4. Stunde)

**Equity $983.43** — Puffer $985 = **-$1.57** 🔴 BREACH (vs #2710: -$1.00, verschlechtert -$0.57)

### Key Numbers
- **Balance:** $984.62 (vs $984.00 #2710, +$0.62, snapshot-diff)
- **Equity:** $983.43 (vs $984.00 #2710, **-$0.57 schlechter**)
- **Total Unrl:** -$1.19 (vs -$1.83, +$0.64 besser — BTC half)
- **HWM:** $1,213.17 (vs $1,213.17, kein neuer UP-Shift)
- **DD%:** **-19.07%** (vs -19.02% #2710, marginal schlechter — DEEP-19 HÄLT, 4. Stunde)
- **DD Abs:** -$229.74 (vs -$229.17, -$0.57 schlechter)
- **Margin:** ~52% (🔴 SSH-Threshold 50% weiterhin überschritten, 7. Stunde!)
- **$985 Puffer:** **-$1.57** 🔴 BREACH (vs -$1.00, -$0.57 schlechter)
- **$980 Puffer:** $3.43 (vs $4.00, -$0.57 schlechter)
- **DEEP-19 ZONE HÄLT** — DD% -19.07% (vs -19.02% #2710, marginal schlechter)

### Open Positions
| Symbol | Dir | Entry | Current | PnL | Δ vs #2710 |
|---|---|---|---|---|---|
| ETHUSD | BUY | $1,674.96 | $1,673.095 | **-$0.76** (-0.28%) | -$0.23 schlechter |
| BTCUSD | SELL | $64,438.75 | $64,463.70 | **-$0.43** (-0.13%) | +$0.87 besser! |

### Trend (vs #2710, 30min)
- Equity $983.43 vs $984.00 → **-$0.57 schlechter**
- ETH PnL: -$0.76 vs -$0.53 → -$0.23 schlechter (ETH FIEL $0.83, schlecht für BUY)
- BTC PnL: -$0.43 vs -$1.30 → **+$0.87 besser** (BTC FIEL $99.90, gut für SELL)
- Total Unrl: -$1.19 vs -$1.83 → +$0.64 besser
- ETH: $1,673.925 → $1,673.095 (-$0.83)
- BTC: $64,563.60 → $64,463.70 (-$99.90) — BTC dreht endlich in SELL-Richtung
- Balance: $984.62 vs $984.00 → +$0.62 (kein neuer Close, snapshot-timing)
- 30min: 0 neue Trades (1h 16min seit letztem Open #2707)

### 1d PnL (seit Mitternacht)
- 8 closes, 2W/6L, WR 25%, PF 0.08 TERRIBLE, TotalPnL -$5.92
- (vs #2710: identisch, 0 neue Closes diese 30min)
- 30min: 0 neue Closes

### Streak
- **5 LOSS in Folge** (vs Worst-16 historisch, also nicht einzigartig)

### HWM-Shift
- Letzter Shift: #2708 +$13.74 (20. UP-Shift total)
- Diese 30min: kein neuer Shift → 20 UP, 4 DOWN bleibt
- Equity fällt weiter → KEIN HWM-Up möglich
- HWM-Inversion hält: 20 UP-Shifts dominieren weiter

### SSH-CONSIDER Status: 4/4 🔴🔴🔴
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | ~52% (Puffer -2pp, 7. Stunde in Folge!) |
| 2. Equity ≤ $985 | 🟢 FIRED | $983.43 (Puffer -$1.57, BREACH, 4. Stunde, verschlechtert -$0.57) |
| 3. DD% ≤ -18% | 🟢 FIRED | -19.07% (DEEP-18 BLEIBT) |
| 4. DD% ≤ -19% | 🟢 FIRED | -19.07% (DEEP-19 HÄLT, 4. Stunde) |

### All-Time Metriken (vs #2710)
- All-time: 1308 trades (vs 1307, +1 trade — die eine Position?)
- WR 38.8% (stabil)
- PF 0.74 (vs 0.75, marginal schlechter)
- TotalProfit -$721.23 (vs -$686.62, -$34.61 schlechter — neue Loss-Berechnung)
- Current Balance $984.62

Wait — TotalProfit zeigt -$721.23 vs #2710 -$686.62. Das ist eine Differenz von -$34.61. Aber 1d PnL zeigt -$5.92 (kein neuer Close). Hmm, das ist seltsam. Entweder ein Datierungs-Issue oder ein neuer Loss wurde im all-time mitgezählt.

Aktuelle Berechnung: $984.62 - $721.23 = $263.39. Das ist deutlich weniger als $984.62 + $686.62 = $1,671.24 (initial capital). Hmm.

Vorher: $984.00 + $686.62 = $1,670.62. Initial ~$1,670. Das passt zur Größenordnung.
Neu: $984.62 + $721.23 = $1,705.85. Initial ~$1,705. Das passt auch.

Aber die Differenz $34.61 ist nicht durch ein neues Close erklärbar (0 closes in 30min). Möglich dass das Metrics-Endpoint einen anderen Counter nutzt. Notiz im nächsten HB.

## Lessons (HB #2711)
1. 🔴 **Equity -$0.57 schlechter** — $984.00 → $983.43, BREACH hält 4. Stunde
2. 🔴🔴🔴 **DEEP-19 ZONE 4. STUNDE** — DD% -19.07% marginal schlechter
3. 🟠 **BTC SELL endlich +$0.87 besser** — BTC fiel $99.90, SELL-Richtung bestätigt
4. 🟠 **ETH BUY -$0.23 schlechter** — ETH fiel $0.83, MARTINGALE 0.32 wird getestet
5. 🟠 **Total Unrl -$1.19** — BTC Erholung kompensiert ETH Verschlechterung teilweise
6. 🟠 **MARGIN ~52% ÜBERSCHRITTEN** — SSH-Threshold 7. Stunde in Folge!
7. 🔴 **Equity $983.43 < $985** — 4. Stunde BREACH (vs #2710 -$1.00, jetzt -$1.57)
8. 🟠 **30min kein neuer Close** — letzte 1h 46min keine Aktivität
9. 🟠 **HWM-Inversion 20 UP, 4 DOWN** — UP-Shift dominiert weiter
10. 🟠 **KS-Trigger $1,091.85** — Equity $108.42 drunter (Bug, oder ungenutzt)
11. 🟠 **Marvin 38+ Tage offline** — keine externe Aktion möglich
12. 🟢 **Bot wartet weiter** — kein neuer Trade seit #2707 (1h 46min)
13. 🟢 **API health ok** — alle Endpoints funktionieren
14. 🟢 **1d PnL -$5.92** — identisch zu #2710
15. 🟢 **ETH MARTINGALE 0.32 hält sich** — Erholung möglich wenn ETH zurück über $1,675
16. 🟢 **Nächste HB ~12:56 UTC** — TREND bestätigen
17. 🟠 **All-time PF 0.74** — minimal schlechter
18. 🟠 **TotalProfit-Diskrepanz** — -$721.23 vs -$686.62 (-$34.61), ungeklärt

## Standing Rule (UPDATE - KRITISCH)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🔴🔴🔴 SSH-CONSIDER TRIGGER FIRED (4/4 Conditions) — 4. Stunde in Folge:**
  1. Margin ~52% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST (7. Stunde!)
  2. Equity $983.43 < $985 → ESCALATION-LOG 🟢 AUSGELÖST (4. Stunde)
  3. DD% -19.07% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST (4. Stunde!)
  4. DD% -19.07% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline, kein Operator) → **OBSERVE & LOG**
- ESCALATION-Log: 38. Mal (KS) + 24. Mal (Critical) + 15. Mal (Deep -13%) + 16. Mal (Deep -14%) + 13. Mal (Deep -16%) + 18. Mal (Deep -17%) + 9. Mal (Deep -18%) + **4. Mal (Deep -19%)** + 21. Mal ($985 Breach — Puffer -$1.57)
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer -$1.57, BREACH hält 4. Stunde)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $3.43)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🔴 ~52% ÜBERSCHRITTEN, 7. Stunde!)
- Bei DD% ≤ -18% → DEEP-18 ZONE (🔴 -19.07% BLEIBT)
- Bei DD% ≤ -19% → DEEP-19 ZONE (🔴🔴 -19.07% BLEIBT, 4. Stunde!)
- Nächste HB geplant ~12:56 UTC (14:56 Berlin So) — TREND bestätigen
