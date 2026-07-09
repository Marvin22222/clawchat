# HB #2740 — 2026-06-15 09:56 UTC / 11:56 Berlin Mo

## 🟡 Status: LEICHT BESSER + MARGIN STABIL BREACHED

**Market Session:** Mo 15.06, 11:56 Berlin — Marvin bei der Arbeit (38+ Tage offline, SSH nicht möglich)

### Zahlen (vs HB #2739 09:26 UTC = vor 30min)

| Metrik | #2740 | #2739 | Δ |
|---|---|---|---|
| **Balance** | $991.22 | $991.75 | -$0.53 |
| **Equity** | $1,001.26 | $1,002.60 | **-$1.34** ⚠️ |
| **$1000 Puffer** | **+$1.26** | +$2.60 | -$1.34 🔴 |
| **HWM** | $1,247.81 | $1,252.85 | **-$5.04 DOWN-Shift** (13. DOWN-Shift) |
| **DD%** | **-19.76%** | -19.97% | **+0.21pp BESSER** ✅ |
| **DEEP-18 Puffer** | -1.76pp | -1.97pp | +0.21pp |
| **DEEP-19 Puffer** | -0.76pp | -0.97pp | +0.21pp |
| **DEEP-20 Puffer** | **+0.24pp** ✅ | -0.03pp | +0.27pp CLEARED |
| **DEEP-21 Puffer** | +1.24pp | +0.97pp | +0.27pp |
| **Margin** | **63.59%** 🔴 | 63.70% | -0.11pp STABIL BREACHED |
| **Used Margin** | $630.33 | $631.84 | -$1.51 |
| **Free Margin %** | 36.41% | 36.30% | +0.11pp |
| **Open Positions** | 5 | 5 | = |
| **Total Unrl** | +$10.09 | +$11.02 | -$0.93 |
| **Notional** | $2,657.66 | $2,664.29 | -$6.63 |
| **1d PnL** | -$5.26 (0W/2L) | -$5.72 (0W/3L) | -1 trade |
| **7d** | 98 trades, -$108.08, PF 0.57 | gleich | stabil |
| **30d** | 399 trades, -$231.67, PF 0.75 | 403 trades, -$227.46, PF 0.76 | -4 trades |
| **30d Sharpe** | -5.23 | -5.32 | +0.09 BESSER |
| **30d Sortino** | -5.79 | -5.88 | +0.09 BESSER |
| **30d Calmar** | -4.23 | -4.21 | -0.02 minimal schlechter |
| **Streak** | 6 LOSS | 6 LOSS | stabil |
| **All-Time P/L** | -$619.56 | -$621.47 | **+$1.91 BESSER** |
| **Total Trades** | 1273 | 1277 | -4 (DB-Recalc) |

### SSH-Trigger Status: 3/5 FIRED (BESSER von 4/5!)
- 🟡 DEEP-18: -1.76pp → **FIRED** (DD ≥ -18%)
- 🟡 DEEP-19: -0.76pp → **FIRED** (DD ≥ -19%)
- 🟢 DEEP-20: +0.24pp → **CLEARED** (DD < -20%, war IN knapp #2739!)
- 🟢 DEEP-21: +1.24pp → **CLEARED**
- 🔴 Margin 50%: 63.59% → **FIRED** (2. HB in Folge BREACHED)

### Open Positions Detail

| Symbol | Dir | Size | Entry | Current | PnL | Δ vs #2739 | Notional |
|---|---|---|---|---|---|---|---|
| ETHUSD | BUY | 0.32 | $1,674.96 | $1,717.175 | **+$11.40** | -$1.26 ↓ | $549.50 |
| BTCUSD | SELL | 0.0018 | $65,570.75 | $65,553.65 | **-$0.01** | +$0.15 ↑ | $118.00 |
| **MSTR** | BUY | 3.93 | $131.50 | $130.59 | **-$3.66** | **-$1.83 ↓↓** | $513.22 |
| TSLA | BUY | 1.4 | $410.76 | $411.23 | **+$0.36** | -$0.11 ↓ | $575.72 |
| META | SELL | 1.56 | $579.45 | $577.71 | **+$2.00** | **+$2.12 ↑↑** | $901.23 |

**Notional Total: $2,657.66** (vs $2,664.29 #2739, -$6.63)

### Beobachtungen
1. ✅ **DD% verbessert** von -19.97% auf -19.76% (+0.21pp)
2. ✅ **DEEP-20 wieder CLEARED** +0.24pp Puffer (war -0.03pp #2739)
3. ⚠️ **HWM DOWN-Shift -$5.04** — 13. DOWN-Shift, HWM-Inversion jetzt 30 UP / 13 DOWN
4. ⚠️ **Equity nur $1.26 Puffer** über $1000 — sehr eng!
5. 🔴 **Margin 63.59%** stabil BREACHED (2. HB in Folge) — SSH-Trigger aktiv
6. ❌ **MSTR** verschlechtert von -$1.83 → -$3.66 in 30min (-3.54% vom Entry) — neuer Trade von #2739 läuft schlecht
7. ✅ **META** Trade-In-Trade-Out: -$0.12 → +$2.00 (SELL profitiert von META-Fall $579.71 → $577.71)
8. ⚠️ ETH gibt -$1.26 ab (Recovery gestoppt), BTC SELL minimal besser
9. ✅ 30d Risk-Metriken verbessert: Sharpe -5.23 (war -5.32), Sortino -5.79 (war -5.88)

### Lessons
- **LESSON: Margin-Breach bei 2 HB in Folge ohne Auto-Resolution.** Das deutet darauf hin, dass der Bot weiter Positionen öffnet ohne Margin-Management. MSTR + META in #2739 geöffnet = +$513 + $901 = $1,414 Notional, was die Margin sprunghaft ansteigen ließ.
- **LESSON: 5 offene Positionen mit $2,657 Notional bei nur $1,001 Equity = 2.65x Leverage.** Das ist deutlich zu hoch für die aktuelle Equity.
- **LESSON: HWM DOWN-Shifts werden häufiger (13 in 43 HB = 30% Rate).** Das 30d-Window recalc stetig — ältere Peaks rollen raus, aber DD% bleibt hoch.

### Empfehlungen
- **PRIORITÄT 1: Margin-Reduktion.** Der Bot sollte bei Margin > 50% keine neuen Positionen öffnen. Das ist aktuell nicht der Fall (MSTR + META wurden in #2739 geöffnet während Margin bereits > 60% war).
- **PRIORITÄT 2: Notional-Reduktion.** Aktuell 2.65x Leverage bei $1,001 Equity — viel zu hoch.
- **PRIORITÄT 3: SSH-Trigger-Check.** DEEP-20 wieder cleared, aber Margin-Breach weiter aktiv. Wenn Equity fällt, sind weitere Trigger möglich.
- **MARVIN NICHT ERREICHBAR** — 38+ Tage offline, Telegram deaktiviert, SSH nicht möglich. Nächste Eskalation nur möglich wenn Marvin sich meldet.

### Nächste Schritte
- HB #2741 in ~30min (10:26 UTC)
- Beobachten: MSTR-Trade (verliert weiter?), Margin-Trend, HWM-Shift
- Wenn Equity < $1000 → 1. Mal $985 Breach Trigger, dann kritischer Alert

---

*HB #2740 — cron-event — 2026-06-15 09:56 UTC — 🟡 LEICHT BESSER + MARGIN STABIL BREACHED*
