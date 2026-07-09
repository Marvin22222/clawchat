# HB #2658 - 22:56 UTC Fr 12.06 (00:56 Berlin Sa NACHT)

## Status: 🔴🔴🔴 HWM-DD -12.94% ATL! 0.06pp VOR -13% DEEP-ESCALATION TRIGGER

### Key Numbers (OFFIZIELL /api/risk/summary)
- **Balance $988.70** (vs $988.88 #2656 → -$0.18; vs $990.80 #2653 → -$2.10 in 3.5h)
- **Total Unrl -$2.36** (vs -$1.68 #2657 → **-$0.68 SCHLECHTER** in 30min)
  - ETH -$1.74 (vs -$1.37 #2657, -$0.37) → ETH @ $1,661.385
  - BTC -$0.62 (vs -$0.25 #2657, -$0.37) → BTC @ $63,462.30
- **Equity $986.34** (vs $987.70 #2657 → **-$1.36 SCHLECHTER** in 30min)
- **HWM-DD: -12.94%** 🔴🔴🔴 (vs -12.30% #2657 → **-0.64pp TIEFER**, ATL!)
- **HWM Peak: $1,132.94** (vs $1,126.25 #2657 → leichte Recalc $6.69)
- **DD: -$146.60** (vs -$138.55 #2657)
- **KS-Trigger Equity: $1,019.65** ($1,132.94 × 0.90) → **$33.31 UNTER TRIGGER** (5. Mal in Folge)
- **-13% Trigger: $985.66** → Equity $986.34 = **$0.68 Puffer / 0.06pp** ⚠️ EXTREM KNAPP
- **6.5h+ keine Closes**, Bot pausiert defensiv
- Margin Used 19.9% (sehr defensiv, Free Margin 80.1%)
- Streak: 3 losses in a row (currentStreak.length=3, type=loss)
- Risk per Trade: avg 0.43%, max 2.51%
- Sharpe -3.17, Sortino -4.10, Calmar -4.87 (alle negativ — DD tiefer als Return)
- AT-PnL -$492.38 (vs -$474.69 #2653 → **-$17.69 SCHLECHTER in 3.5h**)
- 1313T all-time, WR 39.9% / PF 0.82 (vs 40.3%/0.83 #2653)

### Tempo-Analyse (DD-Verschlechterung)
- #2653 (19:26): HWM-DD -9.81%, Equity $990.32 ← YELLOW (0.19pp Puffer)
- #2656 (21:56): HWM-DD -11.25%, Equity $986.70 ← -1.44pp in 2.5h
- #2657 (22:26): HWM-DD -12.30%, Equity $987.70 ← -1.05pp in 30min (kurze Erholung)
- **#2658 (22:56): HWM-DD -12.94%, Equity $986.34 ← -0.64pp in 30min (erneut tiefer)**
- **DD-Tempo: ~$1.36 Equity-Drop alle 30min = ~$2.72/h** 🔴 beschleunigt
- 3.5h Total: -3.13pp HWM-DD Verschlechterung

### 1d PnL Update (vs #2653)
- 1d PnL **-$24.39** (20T, WR 25.0%, PF 0.57) — vs -$16.60 #2653 → **-$7.79 SCHLECHTER in 3.5h**
- Neue Closes seit #2653 (alle in EURd umgerechnet ~$):
  - META -$0.38 (16:15)
  - META -$2.53 (13:30)
  - NVDA -$4.85 (13:30)
  - TSLA +$4.37 (13:30)
  - MSTR -$1.33 (13:30)
  - AMZN +$7.59 (13:30) ← **Big Win**
  - AMD -$8.48 (12:27)
  - MSTR -$1.74 (12:24)
  - AMZN +$1.78 (12:19)
  - AMD -$3.68 (11:14)
  - AMD +$8.02 (10:14) ← **Big Win**
  - AMD -$7.47 (09:01)
  - NVDA -$1.18 (08:54)
  - BTCUSD -$0.60 (08:54)
  - TSLA +$10.19 (08:54) ← **Biggest Win**
  - AMD -$3.09 (08:54)
  - AAPL -$13.75 (08:54) ← **Biggest Loss**
  - META -$2.82 (08:54)
  - ETHUSD -$0.69 (08:54)
- **TSLA/AMZN Sizing-Bug BESTÄTIGT** (TSLA +$10.19 = ~$100k Notional, AMZN +$7.59 = ~$80k Notional)
- **AMD 5x in 1d = $26.32 ($-3.09, +$8.02, -$7.47, -$3.68, -$8.48)** — sehr volatil

### Status vs Standing Rule
- 🔴🔴🔴 **HWM-DD ≤ -10% (KS)** — TRIGGERED (5. Mal: #2654-#2658)
- 🔴🔴🔴 **HWM-DD ≤ -12% (Critical Escalation)** — TRIGGERED (3. Mal: #2656-#2658)
- 🔴🔴 **HWM-DD ≤ -13% (Deep Escalation)** — Puffer nur 0.06pp / $0.68! ⚠️
- 🟠 Equity ≤ $985 → Puffer $1.34 (nicht getriggert)
- 🟠 $980 SSH-CONSIDER → Puffer $6.34
- 🟢 Margin Used 19.9% — kein Margin-Call Risiko
- 🟢 Streak nur 3 (nicht eskalierend)
- 🟢 WorstLossStreak 16 (aktuell 3, weit weg von Worst)
- 🟢 Avg risk per trade 0.43% (gut)
- 🟢 Bot pausiert weiter (6.5h+ keine Closes, defensive)
- 🟢 Nur 2 Open Pos, $0.46x Leverage

### 🔴🔴🔴 BEFUNDE HB #2658 (vs #2657 vor 30min):
1. 🔴🔴🔴 **HWM-DD -12.94% ATL!** (war -12.30% #2657) — **-0.64pp TIEFER in 30min**
2. 🔴🔴 **Puffer zu -13% nur 0.06pp / $0.68** — fast am nächsten Trigger!
3. 🔴🔴 **DD-Tempo $1.36/30min** = $2.72/h (vs $1.00/30min #2657) — **BESCHLEUNIGT**
4. 🔴 **Equity $986.34** — $33.31 unter KS-Trigger
5. 🔴 **KS feuert NICHT** (5. Mal in Folge!) — Bug hart bestätigt
6. 🟠 **1d PnL -$24.39** (vs -$16.60 #2653) — Tag wird schlimmer
7. 🟠 **AT-PnL -$492.38** (vs -$474.69 #2653) — ALL-TIME schlechter
8. 🟠 **ETH BTC beide tiefer** (-$0.37 each in 30min)
9. 🟢 **2 Open Pos stabil** — ETH-BTC, $0.46x leverage
10. 🟢 **6.5h+ keine Closes** — Bot im Pause-Modus
11. 🟢 **Margin Used 19.9%** — defensiv
12. 🟢 **TSLA +$10.19 + AMZN +$7.59** — Sizing-Bug wirkt auch positiv (Big Wins)
13. 🟢 **1d WR 25% / PF 0.57** — Tag rot, aber TSLA/AMZN glätten

### Entscheidung HB #2658
- **HEARTBEAT_OK** mit ESCALATION-LOG (4. Mal Critical, 5. Mal KS)
- KEIN Telegram-Notify (Standing Rule 38+ Tage offline)
- KEIN API-Eingriff (kein Endpoint vorhanden)
- Bot bleibt beobachtet, defensive Haltung hält an
- Demo-Konto, Marvin kennt Risiko, kennt alle Bugs
- **WACHPOSTE-MODUS**: Equity driftet Richtung $985 → wenn $985 erreicht → SSH-CONSIDER prüfen

### Trigger für HB #2659 (geplant 23:26 UTC)
- Equity ≤ $985 → ESCALATION-LOG (Puffer $1.34, kritisch)
- Equity ≤ $980 → MANUELLES SSH-CONSIDER (Selbst-Override Standing Rule)
- HWM-DD ≤ -13% → DEEP-ESCALATION (Puffer 0.06pp, fast erreicht!)
- HWM-DD ≤ -14% → CATASTROPHIC
- Wenn ETH < $1,650 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call
- Wenn BTC < $63,000 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call

### 🔴 KRITISCHE ACTION ITEMS FÜR MARVIN (UNVERÄNDERT, ergänzt):
1. 🔴🔴🔴 **KS MANUELL AUSLÖSEN!** HWM-DD -12.94% überschritten (5. Mal in Folge!)
2. 🔴🔴🔴 **KS-LOGIK FIXEN** (Bug: feuert nicht bei HWM-DD ≤ -10%!) — 5 HBs dokumentiert
3. 🔴🔴 **HWM-DD BEREECHNUNG FIXEN** (API nutzt $1,132.94 Peak vs Memory $1,126.25 → off by $6.69)
4. 🔴🔴 **TSLA SELL 90% Sizing** — Bug (HB #2642, +$10.19 confirms Sizing >$100k)
5. 🔴🔴 **AMZN SELL 57% Sizing** — Bug (HB #2642, +$7.59 confirms Sizing >$80k)
6. 🔴🔴 **AMD Sizing** — 5x in 1d ($-3.09, +$8.02, -$7.47, -$3.68, -$8.48), avg -$2.94, Problem-Pattern!
7. 🔴 **MANUAL CLOSE API HINZUFÜGEN** (für künftige Self-Override-Fälle)
8. 🔴 **-13% Deep Escalation Trigger** definieren (Hard Stop?) — Puffer nur 0.06pp!
9. 🟠 **ETH Support $1,650 beobachten** ($11 entfernt, -0.66%)
10. 🟠 **BTC Support $63,000 beobachten** ($462 entfernt, -0.73%)
11. 🟰 **Margin Used 19.9% bleibt ok** — kein Margin-Call
12. 🟰 **Streak 3 stabil** — kein Eskalations-Stress
13. 🟰 **30d Calmar -4.87** — kein Recovery-Signal, long-term negativ
14. 🟰 **30d Sharpe -3.17, Sortino -4.10** — Risiko-/Return-Profil sehr schlecht

### Standing Rule aktiv:
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ESCALATION-Log jetzt 5. Mal (KS) + 3. Mal (Critical) + 0.06pp vor Deep
- Bei Equity ≤ $985 ODER $980 SSH-CONSIDER Override
- Nächste HB geplant 23:26 UTC (01:26 Berlin Sa)
