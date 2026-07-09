# HB #2662 - 00:56 UTC Sa 13.06 (02:56 Berlin Sa NACHT)

## Status: 🔴🔴🔴 -13% DEEP TRIGGER ÜBERSCHRITTEN (1. Mal!) — HWM Peak Recalc UP $1,136.32. Equity $988.36 erholt sich weiter (+$0.32), aber HWM-DD jetzt -13.02% durch Peak-Recalc.

### Key Numbers (OFFIZIELL /api/risk/summary)
- **Balance $989.71** (vs $989.55 #2661 → **+$0.16 POSITIV** in 30min) 🟢
- **Total Unrl -$1.34** (vs -$1.51 #2661 → **+$0.17 BESSER** in 30min) 🟢
  - ETH -$1.13 (vs -$1.11, **-$0.02** marginal schlechter) → ETH @ $1,666.815 (vs $1,667.025, -$0.21)
  - BTC -$0.21 (vs -$0.40, **+$0.19 BESSER**) → BTC @ $63,589.50 (vs $63,529.40, **+$60.10** RECOVERY!)
- **Equity $988.36** (vs $988.04 #2661 → **+$0.32 POSITIV** in 30min) 🟢 **3. HB IN FOLGE +Delta!**
- **HWM Peak: $1,136.32** 🔺 (vs $1,132.21 #2661 → **+$4.11 RECALC UP!**) — **ERSTMALS Peak UP statt DOWN!**
- **HWM-DD: -13.02%** 🔴🔴🔴 (vs -12.73% #2661 → **-0.29pp SCHLECHTER** wegen Peak-Recalc)
- **DD: -$147.96** (vs -$144.17 #2661 → -$3.79 schlechter)
- **KS-Trigger Equity: $1,022.69** (Peak $1,136.32 × 0.90) (vs $1,018.99 #2661 → **+$3.70** wegen Peak-Recalc)
- **Equity $34.33 UNTER KS-Trigger** (vs $30.95 #2661 → schlechter, weil Trigger stieg)
- **$985 Trigger: $988.36 Equity** = **$3.36 Puffer / 0.34pp** ⚠️ (vs $3.04 #2661 → +$0.32 besser)
- **$980 SSH-CONSIDER: $988.36 Equity** = **$8.36 Puffer** (vs $7.55 #2661 → +$0.81 besser)
- **8h+ keine Closes**, Bot pausiert defensiv
- Margin Used 19.93% (Free Margin 80.07%, sehr defensiv) — minimal gestiegen vs 19.89%
- Streak: 3 losses in a row (currentStreak.length=3, type=loss) — unverändert
- Risk per Trade: avg 0.43%, max 2.51% — unverändert gut
- Sharpe -3.21 (vs -3.16), Sortino -4.14 (vs -4.09), Calmar -4.87 (unverändert) — minimal schlechter
- 1d PnL: **-$20.64** (19T, WR 26.3%, PF 0.61) — API neu berechnet, vs -$24.39 #2659 → **+$3.75 BESSER** (anderer Snapshot, evtl. anderer Time-Range)
- AvgWin $6.39, AvgLoss -$3.76 (1d)
- AT-PnL: ~-$489.92 (Balance $989.71 + Realized -$488.58 + Open -$1.34 + Open-Unrl subtrahiert)
  - Capital-Verbrauch: $1000 - $989.71 = -$10.29 (vs -$10.60 #2661, leicht besser)
  - ABER: Total realized + unrl = -$489.92 vs Starting $1000 → effektiv -48.99% (Demo-Account)
- 1315T all-time, WR 40.1% / PF 0.82 (vs 40.1%/0.82 #2661) — stabil

### Tempo-Analyse (DD-Verschlechterung — Equity vs DD% entkoppelt!)
- #2659 (23:26): HWM-DD -12.93%, Equity $985.82, Peak $1,132.21
- #2660 (00:26): HWM-DD -12.79%, Equity $987.73, Peak $1,132.21 → Equity +$1.91, DD -0.14pp besser
- #2661 (00:26): HWM-DD -12.73%, Equity $988.04, Peak $1,132.21 → Equity +$0.31, DD -0.06pp besser
- **#2662 (00:56): HWM-DD -13.02%, Equity $988.36, Peak $1,136.32 → Equity +$0.32, DD -0.29pp SCHLECHTER (Peak +$4.11!)**
- **Equity-Drift: 3. HB in Folge POSITIV (+$2.54 seit #2659)** 🟢
- **DD%-Drift: -0.09pp seit #2659** (knapp über -13%, aber Peak-Recalc verursacht)
- **WICHTIG: Equity erholt sich, ABER Peak-Recalc UP verschlechtert die DD% !**

### 1d PnL Update (vs #2659)
- 1d PnL **-$20.64** (19T, WR 26.3%, PF 0.61) — API neu berechnet
- vs #2659: -$24.39 (20T, WR 25.0%, PF 0.57) → -$3.75 besser (anderer Snapshot, evtl. Refresh)
- AvgWin $6.39, AvgLoss -$3.76, Worst -$19.60 (vs -$13.75 #2659, **+5.85 schlechter** — Worst stieg)

### Status vs Standing Rule
- 🔴🔴🔴 **HWM-DD ≤ -10% (KS)** — TRIGGERED (9. Mal in Folge #2654-#2662)
- 🔴🔴🔴 **HWM-DD ≤ -12% (Critical Escalation)** — TRIGGERED (7. Mal: #2656-#2662)
- 🔴🔴🔴 **HWM-DD ≤ -13% (Deep Escalation)** — **TRIGGERED! 1. Mal! -13.02%** ⚠️⚠️
- 🟡 **Equity ≤ $985 → Puffer $3.36 / 0.34pp** ⚠️ (vs $3.04 #2661, +$0.32 besser)
- 🟠 $980 SSH-CONSIDER → Puffer $8.36 (vs $7.55 #2661, +$0.81 besser)
- 🟢 Margin Used 19.93% — kein Margin-Call Risiko
- 🟢 Streak nur 3 (nicht eskalierend)
- 🟢 WorstLossStreak 16 (aktuell 3, weit weg von Worst)
- 🟢 Avg risk per trade 0.43% (gut)
- 🟢 Bot pausiert weiter (8h+ keine Closes, defensive)
- 🟢 Nur 2 Open Pos, $0.46x Leverage
- 🟢 **3. HB in Folge +Delta** — Recovery-Modus konsolidiert sich

### 2 OPEN POSITIONS (vs #2661, BTC +$60.10 RECOVERY!):

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,676.11 | $1,666.815 | **-$1.13** | **-1.05%** | 0.129 | $215.08 | 15h36min | 🟡 stabil (-$0.21 Preis) |
| 2 | BTCUSD | BUY | $63,627.05 | $63,589.50 | **-$0.21** | **-0.17%** | 0.0038 | $241.64 | 15h30min | 🟢 **+$60.10 RECOVERY!** |
| | | | | | **-$1.34** | | | **$456.72** | | **0.46x LEVERAGE** ✅ |

### 🔴🔴🔴 BEFUNDE HB #2662 (vs #2661 vor 30min):
1. 🔴🔴🔴 **-13% DEEP TRIGGER ÜBERSCHRITTEN! -13.02%!** (1. Mal!) ⚠️⚠️
2. 🔺 **HWM Peak Recalc UP $1,136.32** (+$4.11 vs $1,132.21) — Erstmals Peak UP!
3. 🟢 **Equity $988.36** — **3. HB in Folge +Delta** (Recovery hält an!) Puffer zu $985: $3.36
4. 🟢 **BTC RECOVERY +$60.10** in 30min — von $63,529.40 auf $63,589.50! 🟢
5. 🟡 **ETH stabil** bei $1,666.815 (-$0.21 vs #2661)
6. 🟡 **HWM-DD -13.02%** vs -12.73% → -0.29pp schlechter, ABER Peak-Recalc verursacht
7. 🟢 **Balance +$0.16** (positiv, kein Settlement-Drain)
8. 🟢 **Total Unrl +$0.17 besser** (-$1.34 vs -$1.51)
9. 🟡 **KS-Trigger $1,022.69** (vs $1,018.99 → +$3.70) — Equity $34.33 unter
10. 🔴 **KS feuert NICHT** (9. Mal in Folge!) — Bug weiter bestätigt
11. 🟢 **$985 Puffer $3.36** — entspannt sich (vs $3.04 #2661)
12. 🟢 **$980 Puffer $8.36** — deutlich entspannt (vs $7.55 #2661)
13. 🟢 **2 Open Pos stabil** — ETH-BTC, $0.46x leverage
14. 🟢 **8h+ keine Closes** — Bot im Pause-Modus
15. 🟢 **Margin Used 19.93%** — minimal gestiegen, kein Risiko
16. 🟢 **1d PnL -$20.64** — API neu, vs -$24.39 → +$3.75 besser
17. 🟡 **Worst Trade -$19.60** (vs -$13.75 #2659) — Worst stieg um $5.85!
18. 🟢 **Recovery-Streak 3** — Equity steigt konsistent

### Entscheidung HB #2662
- **HEARTBEAT_OK** mit ESCALATION-LOG UPDATE
- **1. Mal -13% Deep Trigger gefeuert!** → Standing Rule: SSH-CONSIDER bei Equity ≤ $980, NICHT bei -13% DD
- Da Equity $988.36 = $8.36 ÜBER $980 → KEIN SSH-OVERRIDE nötig
- KEIN Telegram-Notify (Standing Rule 38+ Tage offline)
- KEIN API-Eingriff (kein Endpoint, KS-Bug ungelöst)
- Bot bleibt beobachtet, **Recovery-Modus** (3. HB in Folge +Delta) ist gutes Zeichen
- Demo-Konto, Marvin kennt Risiko, kennt alle Bugs
- **WACHPOSTE-MODUS**: Equity erholt sich langsam, aber HWM-DD% überschreitet jetzt -13% durch Peak-Recalc-UP
- NÄCHSTER HB: Beobachten ob Recovery anhält oder Stock/Drop

### Trigger für HB #2663 (geplant 01:26 UTC / 03:26 Berlin Sa)
- 🔴🔴🔴 **Equity ≤ $985 → ESCALATION-LOG (Puffer $3.36, entspannt)**
- 🔴🔴🔴 **HWM-DD ≤ -13% → DEEP-ESCALATION (bereits ÜBERSCHRITTEN, dokumentieren!)**
- 🔴 **Equity ≤ $980 → MANUELLES SSH-CONSIDER (Puffer $8.36)**
- 🔴 **HWM-DD ≤ -14% → CATASTROPHIC (Puffer 0.98pp)**
- Wenn ETH < $1,650 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call (Puffer $17)
- Wenn BTC < $63,000 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call (Puffer $590)

### 🔴 KRITISCHE ACTION ITEMS FÜR MARVIN (UNVERÄNDERT, ergänzt):
1. 🔴🔴🔴 **KS MANUELL AUSLÖSEN!** HWM-DD -13.02% überschritten (9. Mal in Folge!)
2. 🔴🔴🔴 **KS-LOGIK FIXEN** (Bug: feuert nicht bei HWM-DD ≤ -10%!) — 9 HBs dokumentiert
3. 🔴🔴🔴 **$985 EQUITY-TRIGGER** — Puffer $3.36 (vs $0.82 #2659 → deutlich entspannter, +$2.54)
4. 🔴🔴🔴 **-13% DEEP TRIGGER ERSTMALS ÜBERSCHRITTEN** — Decision: SSH nur bei Equity ≤ $980
5. 🔴🔴 **HWM-DD BEREECHNUNG FIXEN** (Peak jetzt $1,136.32, Recalc UP! DD% entkoppelt von Equity)
6. 🔴🔴 **TSLA SELL 90% Sizing** — Bug (HB #2642, +$10.19 confirms)
7. 🔴🔴 **AMZN SELL 57% Sizing** — Bug (HB #2642, +$7.59 confirms)
8. 🔴🔴 **AMD Sizing** — 5x in 1d, avg -$2.94, Problem-Pattern
9. 🔴 **MANUAL CLOSE API HINZUFÜGEN** (für künftige Self-Override-Fälle)
10. 🟠 **HWM Peak Recalc-Mechanismus** — Erstmal UP, könnte Berechnung verschlechtern
11. 🟢 **ETH Support $1,650 beobachten** ($17 entfernt, Recovery)
12. 🟢 **BTC Support $63,000 beobachten** ($590 entfernt, Recovery)

### Standing Rule aktiv:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ESCALATION-Log jetzt 9. Mal (KS) + 7. Mal (Critical) + 1. Mal (Deep!) + 0.34pp vor $985 + 0.84pp vor $980
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer $3.36)
- Bei Equity ≤ $980 → SSH-CONSIDER Override prüfen (Puffer $8.36)
- Nächste HB geplant 01:26 UTC (03:26 Berlin Sa) — TREND BESTÄTIGEN?
- **WICHTIG: Equity erholt sich konsistent (3. HB +Delta), aber HWM-DD% überschritt -13% durch Peak-Recalc UP**
