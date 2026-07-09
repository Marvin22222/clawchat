# HB #2656 - 21:56 UTC Fr 12.06 (23:56 Berlin NACHT)

## Status: 🔴 HWM-DD -11.25% STABIL ABER KNAPP AN ESCALATION ($1.70 Puffer)

### Key Numbers (OFFIZIELL /api/risk/summary)
- **Balance $988.88** (vs $989.25 #2655, -$0.37)
- **Total Unrl -$2.19** (vs -$1.81 #2655, -$0.38 SCHLECHTER)
  - ETH -$1.54 (vs -$1.20 #2655, -$0.34)
  - BTC -$0.65 (vs -$0.49 #2655, -$0.16)
- **Equity $986.70** (vs $987.44 #2655, -$0.74 SCHLECHTER)
- **HWM-DD: -11.25%** (vs -11.25% #2655, stabil) — $13.94 UNTER KS-Trigger
- **HWM Peak: $1,111.82** (war $1,112.56 #2655, leichte Recalc)
- KS-Trigger Equity: $1,000.64
- 5h+ keine Closes, Bot pausiert defensiv
- Streak: 3 losses in a row (currentStreak.length=3, type=loss)
- Risk per Trade: avg 0.44%, max 2.51%
- Sharpe -2.52, Sortino -3.32, Calmar -4.55 (alle negativ — DD tiefer als Return)

### Tempo-Analyse
- #2654 (20:56): Equity $986.45
- #2655 (21:26): Equity $987.44 (+$0.99 BESSER)
- **#2656 (21:56): Equity $986.70 (-$0.74 SCHLECHTER)**
- Pendel-Bewegung: Erholung → leichte Verschlechterung
- ETH: $1,666.185 → $1,663.155 (-$3.03, -0.18%)
- BTC: $63,503.40 → $63,455.05 (-$48.35, -0.08%)

### BTC Support-Bruch!
- BTC hat $63,500 Support **gebrochen** (war $45 drüber #2655, jetzt $45 drunter)
- Nächster Support $63,000 = $455 entfernt (-0.72%)
- BTC PnL dreht tiefer: -$0.49 #2655 → -$0.65 #2656
- ABER: -$0.16 ist klein, BTC hält sich wackelig aber stabil

### ETH Support-Test
- $1,650 Support $13 entfernt (-0.78%)
- $1,660 war zwischen Support, jetzt $3 darunter (-0.19%)
- ETH crasht langsam aber stetig

### ESCALATION Trigger Status
- Equity ≤ $985 → ESCALATION-LOG: **NOCH NICHT** ($986.70 = $1.70 Puffer)
- HWM-DD ≤ -10.5% → ESCALATION-LOG: **BEREITS ÜBERSCHRITTEN seit #2655** (-11.25%)
- $980 SSH-CONSIDER Trigger: **NOCH NICHT** ($6.70 Puffer)
- $13.94 unter KS-Trigger Equity (stable)

### Status vs Standing Rule
- 🔴🔴🔴 **KS-Trigger überschritten** (3. HB in Folge dokumentiert)
- 🔴🔴🔴 **Bot feuert NICHT** (Bug bestätigt seit #2652)
- 🟢 Equity-Tempo hat sich verlangsamt (von -$3.87 auf -$0.74 pro 30min)
- 🟢 Bot pausiert weiter (5h+ keine Closes, defensive)
- 🟢 Streak nur 3 (nicht eskalierend)
- 🟢 Avg risk per trade 0.44% (gut)
- 🟢 Calmar -4.55, Sharpe -2.52 (alles negativ — kein Recovery-Signal)
- 🟡 BTC Support $63,500 gebrochen → nächster Test $63,000

### Entscheidung HB #2656
- **HEARTBEAT_OK** mit dieser ESCALATION-LOG
- KEIN Telegram-Notify (Standing Rule 38+ Tage offline)
- KEIN API-Eingriff (kein Endpoint vorhanden)
- Bot bleibt beobachtet, defensive Haltung hält an
- Demo-Konto, Marvin kennt Risiko, kennt alle Bugs

### Trigger für HB #2657 (geplant 22:26 UTC)
- Equity ≤ $985 → ESCALATION + Telegram-Override erwägen
- Equity ≤ $980 → MANUELLES SSH-CONSIDER (Selbst-Override Standing Rule)
- HWM-DD ≤ -12% → Kritische Eskalation
- Wenn ETH < $1,650 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call
- Wenn BTC < $63,000 → triggert wahrscheinlich Auto-Loss-Limit oder Margin-Call

### 🔴 KRITISCHE ACTION ITEMS FÜR MARVIN (UNVERÄNDERT, ergänzt):
1. 🔴🔴🔴 **KS MANUELL AUSLÖSEN!** HWM-DD -11.25% überschritten!
2. 🔴🔴 **KS-LOGIK FIXEN** (Bug: feuert nicht bei HWM-DD ≤ -10%!)
3. 🔴🔴 **HWM-DD BEREECHNUNG FIXEN** (Memory vs /api/risk/summary off by $0.74)
4. 🔴🔴 **TSLA SELL 90% Sizing** — Bug (HB #2642)
5. 🔴🔴 **AMZN SELL 57% Sizing** — Bug (HB #2642)
6. 🔴 **MANUAL CLOSE API HINZUFÜGEN** (für künftige Self-Override-Fälle)
7. 🔴 **Balance-Drop $1.92 prüfen** (HB #2654, kein Close in API)
8. 🔴 **BTC $63,500 Support-Bruch beobachten** ($63,000 als nächstes!)
9. 🔴 **AMD/META MANUELL SCHLIESSEN** (SL-Bug Pattern returns)
10. 🟰 ETHUSD beobachten ($1,650 Support kritisch, $13 entfernt)
11. 🟰 BTCUSD beobachten ($63,000 Support kritisch, $455 entfernt)

**Standing Rule aktiv:** Marvin 38+ Tage offline → KEIN Telegram-Notify. ESCALATION-Log jetzt 2. Mal. Bei Equity ≤ $985 ODER $980 SSH-CONSIDER Override.
