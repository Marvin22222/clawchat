# HB #2741 — 2026-06-15 10:26 UTC / 12:26 Berlin Mo

## 🟢 Status: BESSER — DD% weiter erholt, ETH treibt, MSTR erholt sich

**Market Session:** Mo 15.06, 12:26 Berlin — Mittag, US-Märkte noch nicht offen (16:30 Berlin), EU-Session aktiv

### Zahlen (vs HB #2740 09:56 UTC = vor 30min)

| Metrik | #2741 | #2740 | Δ |
|---|---|---|---|
| **Balance** | $992.72 | $991.22 | **+$1.50** ✅ |
| **Equity** (impliziert) | **$1,004.36** | $1,001.26 | **+$3.10** ✅ |
| **$1000 Puffer** | **+$4.36** | +$1.26 | +$3.10 ✅ |
| **HWM** | $1,247.81 | $1,247.81 | = (kein UP-Shift) |
| **DD%** | **-19.51%** | -19.76% | **+0.25pp BESSER** ✅ |
| **DEEP-18 Puffer** | -1.51pp | -1.76pp | +0.25pp |
| **DEEP-19 Puffer** | -0.51pp | -0.76pp | +0.25pp |
| **DEEP-20 Puffer** | **+0.49pp** ✅ | +0.24pp | +0.25pp CLEARED (2. HB) |
| **DEEP-21 Puffer** | +1.49pp | +1.24pp | +0.25pp |
| **Margin** (extrapoliert) | **~63%** 🔴 | 63.59% | leicht besser, BREACHED |
| **Open Positions** | 5 | 5 | = (1 Rotation: BTC SELL→BUY) |
| **Total Unrl** | **+$11.64** | +$10.09 | +$1.55 |
| **Notional** | **$2,878.55** | $2,657.66 | **+$220.89** ⚠️ |
| **1d PnL** | -$4.54 (0W/2L) | -$5.26 (0W/2L) | +$0.72 weniger Verlust |
| **7d** | unverändert (98 trades, -$108.08, PF 0.57) | | |
| **30d** | ähnlich (-$231, PF 0.75) | | |
| **Streak** | 6 LOSS | 6 LOSS | stabil |
| **All-Time P/L** | -$619.61 | -$619.56 | -$0.05 (BTC SELL closed) |
| **Total Trades** | 1274 | 1273 | +1 (BTC SELL geschlossen) |

### SSH-Trigger Status: 3/5 FIRED (2 BESSER)
- 🟡 DEEP-18: -1.51pp → **FIRED** (DD ≥ -18%)
- 🟡 DEEP-19: -0.51pp → **FIRED** (DD ≥ -19%)
- 🟢 DEEP-20: +0.49pp → **CLEARED** (2. HB in Folge, Puffer wächst)
- 🟢 DEEP-21: +1.49pp → **CLEARED**
- 🔴 Margin 50%: ~63% → **FIRED** (3. HB in Folge BREACHED)

### Open Positions Detail

| Symbol | Dir | Size | Entry | Current | PnL | Δ vs #2740 | Notional |
|---|---|---|---|---|---|---|---|
| **ETHUSD** | BUY | 0.32 | $1,674.96 | $1,724.715 | **+$13.47** | **+$2.07 ↑↑** | $551.91 |
| MSTR | BUY | 3.93 | $131.50 | $130.77 | **-$3.05** | +$0.61 ↑ | $513.93 |
| TSLA | BUY | 1.4 | $410.76 | $410.815 | **-$0.13** | -$0.49 ↓ | $575.14 |
| META | SELL | 1.56 | $579.45 | $578.48 | **+$0.99** | -$1.01 ↓ | $902.43 |
| **BTCUSD (NEU)** | BUY | **0.0051** | $65,606.65 | $65,714.00 | **+$0.36** | NEW | $335.14 |

**Notional Total: $2,878.55** (vs $2,657.66 #2740, **+$220.89** ⚠️ — BTC-Size 2.83x größer!)

### Trade Activity (seit #2740)
- ✅ **BTCUSD SELL geschlossen** 10:02:48 UTC, PnL **-$0.05** (fast break-even)
- ✅ **BTCUSD BUY geöffnet** 10:02:49 UTC (1 Sekunde später!), Size 0.0051 @ $65,606.65
- ⏱️ **High-Frequency-Rotation** — Bot dreht Position blitzschnell (SELL→BUY in 1s)

### Beobachtungen
1. ✅ **DD% weiter verbessert** -19.51% (3. HB in Folge BESSER: #2739 -19.97% → #2740 -19.76% → #2741 -19.51%)
2. ✅ **DEEP-20 stabil CLEARED** +0.49pp Puffer — die Lage entspannt sich
3. ✅ **ETH-Treiber des Tages** +$13.47 (+5.03%) — größter Gewinner im Portfolio
4. ✅ **MSTR erholt** von -$3.66 auf -$3.05 (+$0.61), noch im Minus aber stabilisiert
5. ⚠️ **BTC-Rotation aggressiv** — SELL mit -$0.05 Verlust geschlossen, sofort BUY mit 2.83x größerer Size
6. ⚠️ **META gibt Gewinn ab** $579.45→$578.48 (META steigt, SELL verliert)
7. ⚠️ **TSLA dreht negativ** $410.76→$410.815 (marginale Bewegung, -$0.13)
8. ⚠️ **Notional +$220.89** durch BTC-Vergrößerung — Risk-Exposure gestiegen
9. ✅ Equity-Puffer $4.36 (war $1.26) — Atempause gewonnen
10. ✅ 1d Verlust schrumpft von -$5.26 auf -$4.54 (eine schlechte Trade ist aus dem 1d-Fenster gerollt)

### Lessons
- **LESSON: Bot rotiert BTC aggressiv** — SELL→BUY in 1 Sekunde, Size fast verdreifacht (0.0018→0.0051). Das deutet auf eine klare Signaldrehung hin (SELL-Setup ungültig → BUY-Trigger), aber das Risk-Management hat die Size nicht begrenzt.
- **LESSON: Margin-Breach jetzt 3 HB in Folge** stabil. Solange Equity nicht weiter fällt, ist das kein akuter Notfall, aber es zeigt: der Bot öffnet Positionen unabhängig von Margin-Status.
- **LESSON: 5 offene Positionen mit $2,878 Notional bei $1,004 Equity = 2.87x Leverage** — höher als #2740 (2.65x). Der Risk-Appetit steigt mit der Erholung.

### Empfehlungen
- **PRIORITÄT 1: Margin-Management-Auto-Stop fehlt.** Margin-Breach 3 HB in Folge, aber Bot eröffnet weiter (BTC-Just-Done). Empfehle Hard-Cap: bei Margin > 60% keine neuen Positionen.
- **PRIORITÄT 2: Notional-Limit pro Trade.** BTC-Rotation 0.0018→0.0051 = 2.83x ohne sichtbare Limit. Max-Notional-per-Trade-Regel würde das verhindern.
- **PRIORITÄT 3: 1d-Verlustserie beobachten.** 0W/2L ist kleines Sample, aber Trend seit Tagen negativ. Wenn US-Markt öffnet (15:30 Berlin, in ~3h), könnte Action zunehmen.
- **MARVIN NICHT ERREICHBAR** — 38+ Tage offline, Telegram/SSH nicht möglich. Keine aktive Intervention möglich.

### Nächste Schritte
- HB #2742 in ~30min (10:56 UTC / 12:56 Berlin)
- Beobachten: MSTR-Trade (erholt sich weiter?), BTC-Rotation (Position hält?), Margin-Trend
- US-Markt öffnet ~14:30 UTC — Volatilität könnte zunehmen

---

*HB #2741 — cron-event — 2026-06-15 10:26 UTC — 🟢 BESSER, DD% -19.51%, ETH treibt, BTC rotiert aggressiv*
