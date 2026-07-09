# HB #2664 - 03:26 UTC Sa 13.06 (05:26 Berlin Sa NACHT)

## Status: 🟡 DEEP-13% ÜBERSCHRITTEN — Equity $987.42 -$1.03 vs HB#2663, Recovery-Streak gebrochen (4+ → -1), $985 Puffer schrumpft auf $2.42. BTC/ETH beide tiefer im Minus. Bot pausiert weiter (17h+).

### Key Numbers (OFFIZIELL /api)
- **Balance $989.26** (vs $989.75 #2663 → **-$0.49 NEGATIV** in 2h) 🟡
- **Total Unrl -$1.84** (vs -$1.30 #2663 → **-$0.54 SCHLECHTER** in 2h) 🟡
  - ETH **-$1.45** (vs -$1.13 #2663 → **-$0.32 tiefer**) → ETH @ $1,664.095 (vs $1,666.855, **-$2.76**)
  - BTC **-$0.39** (vs -$0.17 #2663 → **-$0.22 tiefer**) → BTC @ $63,542.05 (vs $63,598.85, **-$56.80**)
- **Equity $987.42** (vs $988.45 #2663 → **-$1.03 NEGATIV** in 2h) 🟡 **Recovery-Streak 4 GEBROCHEN!**
- **HWM Peak: $1,136.32** (unverändert vs #2663) — Peak stabil, kein Recalc
- **HWM-DD: -13.10%** 🔴🔴🔴 (vs -13.01% #2663 → **-0.09pp SCHLECHTER**)
- **DD: -$148.90** (vs -$147.87 #2663 → -$1.03 schlechter)
- **KS-Trigger Equity: $1,022.69** (Peak $1,136.32 × 0.90) — unverändert
- **Equity $35.27 UNTER KS-Trigger** (vs $34.24 #2663 → -$1.03 schlechter)
- **$985 Trigger: Equity $987.42** = **$2.42 Puffer / 0.25pp** 🔴 (vs $3.45 #2663 → -$1.03 schrumpft)
- **$980 SSH-CONSIDER: $987.42 Equity** = **$7.42 Puffer** (vs $8.45 #2663 → -$1.03 schrumpft)
- **17h+ keine Closes**, Bot pausiert defensiv — ETH @ 1,664 (Support 1,650 = $14 Puffer), BTC @ 63,542 (Support 63,000 = $542 Puffer)
- Margin Used 19.93% (Free Margin 80.07%, sehr defensiv) — unverändert
- Streak: 3 losses in a row — unverändert

### ⚠️ NEUE STATE-ÄNDERUNG: DEEP-13% THRESHOLD ÜBERSCHRITTEN!
- **DEEP-13% Schwelle: $988.60** — Equity $987.42 = **$1.18 UNTER der Schwelle!**
- Letzte HB #2663: Equity $988.45 = $0.15 ÜBER
- → **Crossing nach unten** erfolgt zwischen 02:26 und 03:26 UTC (1h Window)
- Equity-Drift von $988.45 → $987.42 hauptsächlich durch BTC-Drop (-$57) und ETH-Drop (-$2.76)
- 1. HB mit Equity UNTER $988.60 — neue Baseline für DEEP-Status

### Tempo-Analyse (Recovery-Streak 4 GEBROCHEN, 1. negative HB)
- #2659 (23:26): HWM-DD -12.93%, Equity $985.82
- #2660 (00:26): HWM-DD -12.79%, Equity $987.73 → +$1.91
- #2661 (00:26): HWM-DD -12.73%, Equity $988.04 → +$0.31
- #2662 (00:56): HWM-DD -13.02%, Equity $988.36 → +$0.32, Peak-Recalc UP!
- #2663 (01:26): HWM-DD -13.01%, Equity $988.45 → +$0.09 (letzte +Delta HB)
- **#2664 (03:26): HWM-DD -13.10%, Equity $987.42 → -$1.03 (1. negative HB nach 4x +Delta)** 🟡
- **Equity-Drift: +$1.60 über 5 HBs (#2659→#2664), aber -$1.03 letzte HB**
- **DD%-Drift: -0.17pp über 5 HBs (Peak-Recalc dominiert)**
- **WICHTIG: BTC-Drop dominierte die letzte Stunde (-$57 in 2h)**

### 1d/7d PnL Update
- 1d PnL **-$20.64** (19T, WR 26.3%, PF 0.61) — UNVERÄNDERT seit gestern
- 7d PnL **-$62.16** (85T, WR 32.9%, PF 0.73) — UNVERÄNDERT
- AvgWin $5.87, AvgLoss -$3.98, Best $20.55, Worst -$14.57 (7d)
- Letzter Close: 2026-06-12 16:15:24 (META -$0.38) — 11h+ her
- Recovery-Tag: weitere Closes müssten +$20.64 (1d) bzw +$62.16 (7d) bringen

### AT-PnL Update (API recompute)
- AT-PnL **-$515.05** (vs -$502.05 #2663 → **-$13.00 schlechter**)
- TradeCount 1312 (vs 1313 #2663 → -1 trade) — Count-Drift
- WR 40.1%, PF 0.81 — minimal schlechter (PF von 0.82 auf 0.81)
- **API recomputet PnL mit anderer Formel** — Equity bleibt Wahrheit
- Best $24.85, Worst -$19.60 — Worst-Tiefe stabil

### Status vs Standing Rule
- 🔴🔴🔴 **HWM-DD ≤ -10% (KS)** — TRIGGERED (11. Mal in Folge #2654-#2664)
- 🔴🔴🔴 **HWM-DD ≤ -12% (Critical Escalation)** — TRIGGERED (9. Mal: #2656-#2664)
- 🔴🔴🔴 **HWM-DD ≤ -13% (Deep Escalation)** — TRIGGERED (3. Mal: #2662-#2664, jetzt -13.10%)
- 🟡 **Equity ≤ $985 → Puffer $2.42 / 0.25pp** 🔴 (vs $3.45 #2663, -$1.03 schrumpft)
- 🟠 $980 SSH-CONSIDER → Puffer $7.42 (vs $8.45 #2663, -$1.03 schrumpft)
- 🟢 Margin Used 19.93% — kein Margin-Call Risiko
- 🟢 Streak nur 3 (nicht eskalierend)
- 🟢 WorstLossStreak 16 (aktuell 3, weit weg von Worst)
- 🟢 Avg risk per trade 0.43% (gut)
- 🟢 Bot pausiert weiter (17h+ keine Closes, defensive)
- 🟢 Nur 2 Open Pos, $0.46x Leverage
- 🟡 **Recovery-Streak 4 GEBROCHEN** — Equity-Drift wieder negativ

### 2 OPEN POSITIONS (vs #2663, BEIDE TIEFER!):

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,676.11 | $1,664.095 | **-$1.45** | **-1.34%** | 0.129 | $214.70 | 18h06min | 🔴 tiefer (-$0.32 vs #2663) |
| 2 | BTCUSD | BUY | $63,627.05 | $63,542.05 | **-$0.39** | **-0.32%** | 0.0038 | $241.46 | 18h00min | 🔴 tiefer (-$0.22 vs #2663) |
| | | | | | **-$1.84** | | | **$456.16** | | **0.46x LEVERAGE** ✅ |

### 🟡 BEFUNDE HB #2664 (vs #2663 vor 2h):
1. 🟡 **Equity $987.42** — Recovery-Streak 4 GEBROCHEN (-$1.03). Puffer zu $985: $2.42
2. 🟡 **HWM-DD -13.10%** vs -13.01% → -0.09pp schlechter
3. 🟡 **BTC -$56.80 in 2h** — von $63,598.85 auf $63,542.05, jetzt -$0.39 PnL
4. 🟡 **ETH -$2.76 in 2h** — von $1,666.855 auf $1,664.095, jetzt -$1.45 PnL
5. 🟡 **Balance -$0.49** in 2h (kann Micro-Settlement oder Recalc sein)
6. 🟡 **Total Unrl -$0.54 schlechter** (-$1.84 vs -$1.30)
7. 🟢 **HWM Peak stabil $1,136.32** — kein Recalc diese HB
8. 🔴 **$985 Puffer $2.42** — schrumpft schnell (vs $3.45 #2663, -$1.03)
9. 🟠 **$980 Puffer $7.42** — schrumpft (vs $8.45 #2663, -$1.03)
10. 🟢 **2 Open Pos stabil** — ETH-BTC, $0.46x leverage
11. 🟢 **17h+ keine Closes** — Bot im Pause-Modus
12. 🟢 **Margin Used 19.93%** — kein Risiko
13. 🟢 **1d PnL -$20.64** — unverändert (19T, WR 26.3%, PF 0.61)
14. 🟡 **Recovery-Streak 4 GEBROCHEN** — Equity-Drift dreht negativ
15. 🟡 **AT-PnL recompute -$515.05** — API zeigt -$13.00 schlechter, Equity bleibt Wahrheit
16. ⚠️ **DEEP-13% Threshold ÜBERSCHRITTEN** — Equity $1.18 UNTER $988.60 Schwelle

### Entscheidung HB #2664
- **HEARTBEAT_OK** mit ESCALATION-LOG UPDATE
- **3. Mal -13% Deep Trigger** dokumentiert → Standing Rule: SSH-CONSIDER bei Equity ≤ $980, NICHT bei -13% DD
- Da Equity $987.42 = $7.42 ÜBER $980 → KEIN SSH-OVERRIDE nötig
- KEIN Telegram-Notify (Standing Rule 38+ Tage offline, Marvin schläft Samstag 05:26 Berlin)
- KEIN API-Eingriff (kein Endpoint, KS-Bug ungelöst)
- Bot bleibt beobachtet, **DEEP-13% Threshold erstmals aktiv überschritten** (Equity $1.18 unter Schwelle)
- Demo-Konto, Marvin kennt Risiko, kennt alle Bugs
- **WACHPOSTE-MODUS**: Recovery gestoppt, BTC/ETH leicht schwächer, aber Bot pausiert
- NÄCHSTER HB: Beobachten ob $985 Puffer hält oder weiter schrumpft

### Trigger für HB #2665 (geplant 04:26 UTC / 06:26 Berlin Sa)
- 🔴🔴🔴 **Equity ≤ $985 → ESCALATION-LOG (Puffer $2.42, schrumpft)**
- 🔴🔴🔴 **HWM-DD ≤ -13% → DEEP-ESCALATION (bereits ÜBERSCHRITTEN, 3. Mal)**
- 🔴 **Equity ≤ $980 → MANUELLES SSH-CONSIDER (Puffer $7.42)**
- 🔴 **HWM-DD ≤ -14% → CATASTROPHIC (Puffer 0.90pp)**
- Wenn ETH < $1,650 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call (Puffer $14)
- Wenn BTC < $63,000 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call (Puffer $542)

### 🔴 KRITISCHE ACTION ITEMS FÜR MARVIN (UNVERÄNDERT, ergänzt):
1. 🔴🔴🔴 **KS MANUELL AUSLÖSEN!** HWM-DD -13.10% überschritten (11. Mal in Folge!)
2. 🔴🔴🔴 **KS-LOGIK FIXEN** (Bug: feuert nicht bei HWM-DD ≤ -10%!) — 11 HBs dokumentiert
3. 🔴🔴🔴 **$985 EQUITY-TRIGGER** — Puffer $2.42 (vs $3.45 #2663 → -$1.03 schrumpft)
4. 🔴🔴🔴 **-13% DEEP TRIGGER** — 3. Mal, Equity $1.18 UNTER Schwelle, Decision: SSH nur bei Equity ≤ $980
5. 🔴🔴 **HWM-DD BEREECHNUNG FIXEN** (Peak jetzt $1,136.32, Recalc UP! DD% entkoppelt von Equity)
6. 🔴🔴 **TSLA SELL 90% Sizing** — Bug (HB #2642, +$10.19 confirms)
7. 🔴🔴 **AMZN SELL 57% Sizing** — Bug (HB #2642, +$7.59 confirms)
8. 🔴🔴 **AMD Sizing** — 5x in 1d, avg -$2.94, Problem-Pattern
9. 🔴 **MANUAL CLOSE API HINZUFÜGEN** (für künftige Self-Override-Fälle)
10. 🟠 **HWM Peak Recalc-Mechanismus** — Recalc UP! DD% entkoppelt von Equity
11. 🟢 **ETH Support $1,650 beobachten** ($14 entfernt, ETH fällt langsam)
12. 🟢 **BTC Support $63,000 beobachten** ($542 entfernt, stabil aber -$57 letzte 2h)

### Standing Rule aktiv:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ESCALATION-Log jetzt 11. Mal (KS) + 9. Mal (Critical) + 3. Mal (Deep!) + 0.25pp vor $985 + 0.74pp vor $980
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer $2.42)
- Bei Equity ≤ $980 → SSH-CONSIDER Override prüfen (Puffer $7.42)
- Nächste HB geplant 04:26 UTC (06:26 Berlin Sa) — TREND BESTÄTIGEN?
- **WICHTIG: Recovery gestoppt, BTC-Drop dominierte ($-57 in 2h), DEEP-13% aktiv überschritten**
