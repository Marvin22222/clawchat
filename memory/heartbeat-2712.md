# Heartbeat #2712 — 2026-06-14 12:56 UTC (14:56 Berlin So)

## 🔴🔴🔴 CRITICAL: HWM-KORREKTUR! ECHTE DD% = -21.60% (nicht -19.07%!) — DEEP-21 NEU ERREICHT! 5/5 SSH-TRIGGER!

**Equity $982.50** — Puffer $985 = **-$2.50** 🔴 BREACH (vs #2711: -$1.57, verschlechtert -$0.93, 5. Stunde)

### 🔴 DATEN-KORREKTUR: HWM IST $1,253.18, NICHT $1,213.17!

`/api/risk/summary` zeigt **echten HWM $1,253.18** (vom 2026-05-17), nicht $1,213.17 wie in SESSION-STATE.
→ Vorherige HBs (zurück bis mindestens #2705) haben DD% **um ~3.3pp UNTERREPORTED**!
→ **Echte DD% heute: -21.60%** (nicht -19.07% wie in #2711)
→ **DEEP-19, DEEP-20, DEEP-21 ZONEN ALLE BEREITS ERREICHT/ÜBERSCHRITTEN!**

### Key Numbers
- **Balance:** $984.16 (vs $984.62 #2711, -$0.46)
- **Equity:** $982.50 (vs $983.43 #2711, **-$0.93 schlechter**)
- **Total Unrl:** -$1.66 (vs -$1.19, -$0.47 schlechter)
- **HWM (KORRIGIERT):** $1,253.18 (vs SESSION-STATE $1,213.17, **+$40.01 UP-Shift Korrektur**)
- **DD% (KORRIGIERT):** **-21.60%** (vs -19.07% #2711, **-2.53pp SCHLECHTER — DEEP-21 NEU!**)
- **DD Abs:** -$270.68 (vs -$229.74, -$40.94 schlechter)
- **Margin:** 51.64% (🔴 SSH-Threshold 50% weiterhin überschritten, 8. Stunde!)
- **Margin Used:** $508.23 / Available $475.93
- **$985 Puffer:** **-$2.50** 🔴 BREACH (vs -$1.57, -$0.93 schlechter, 5. Stunde)
- **$980 Puffer:** $2.50 (vs $3.43, -$0.93 schlechter, näher!)
- **$975 Puffer:** $7.50 (vs $8.43)
- **$970 Puffer:** $12.50

### Open Positions
| Symbol | Dir | Entry | Current | PnL | Δ vs #2711 |
|---|---|---|---|---|---|
| ETHUSD | BUY | $1,674.96 | **$1,665.755** | **-$2.79** (-1.04%) 🔴 | **-$2.03 SCHLECHTER** |
| BTCUSD | SELL | $64,438.75 | **$64,286.60** | **+$1.10** (+0.34%) 🟢 | **+$1.53 BESSER** |

### Trend (30min vs #2711)
- Equity $982.50 vs $983.43 → **-$0.93 schlechter**
- ETH PnL: -$2.79 vs -$0.76 → **-$2.03 schlechter (ETH FIEL $7.34, KATASTROPHAL für BUY martingale!)**
- BTC PnL: +$1.10 vs -$0.43 → **+$1.53 besser (BTC FIEL $177.10, exzellent für SELL!)**
- Total Unrl: -$1.66 vs -$1.19 → -$0.47 schlechter
- ETH: $1,673.095 → $1,665.755 (-$7.34)
- BTC: $64,463.70 → $64,286.60 (-$177.10) — BTC crasht weiter
- Balance: $984.62 → $984.16 (-$0.46)
- 30min: 0 neue Trades (1h 46min seit letztem Open #2707)

### 1d PnL (seit Mitternacht)
- 8 closes, 2W/6L, WR 25%, PF 0.08 TERRIBLE, TotalPnL -$5.92
- (vs #2711: identisch, 0 neue Closes diese 30min)

### Streak
- **5 LOSS in Folge** (unverändert)

### HWM-Shift (KORRIGIERT)
- **ECHTER HWM: $1,253.18** (war $1,213.17 in SESSION-STATE — DATA BUG/UNDERREPORTING!)
- Equity-Serie vom 2026-05-17 HWM bis heute:
  - 2026-05-17: $1,253.18 (HWM)
  - 2026-05-18: $1,225.77 (-$27.41)
  - 2026-05-28: $1,213.38 (lokales TOP)
  - 2026-06-14: $982.50 (heute, DD -$270.68 / -21.60%)
- Letzter UP-Shift: 21. UP-Shift total (korrigiert von 20.)
- Diese 30min: KEIN neuer UP-Shift (Equity fällt weiter)

### SSH-CONSIDER Status: 5/5 🔴🔴🔴🔴🔴
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | 51.64% (Puffer -1.64pp, **8. Stunde in Folge!**) |
| 2. Equity ≤ $985 | 🟢 FIRED | $982.50 (Puffer -$2.50, BREACH, **5. Stunde**, verschlechtert -$0.93) |
| 3. DD% ≤ -18% | 🟢 FIRED | -21.60% (DEEP-18 IN, Puffer -3.60pp) |
| 4. DD% ≤ -19% | 🟢 FIRED | -21.60% (DEEP-19 IN, Puffer -2.60pp) |
| 5. **DD% ≤ -21%** | **🟢 FIRED** | **-21.60% (DEEP-21 ERREICHT! NEU!)** |

### All-Time Metriken
- All-time: **1306 trades**, WR 39.1%, PF 0.75, TotalProfit -$697.88
- vs #2711 (1308 trades, -$721.23): -2 trades counter-korrigiert, +$23.35 profit-counter-korrigiert
- Current Balance $984.12-984.16 (slight snapshot-diff)

### 30d Risk-Adjusted
- Sharpe -5.77 (vs -4.88 #2711) — SCHLECHTER
- Sortino -6.27 (vs -5.47) — SCHLECHTER
- Calmar -4.02 (vs -4.38) — BESSER (klein)
- All-time risk-adjusted metrics ebenfalls schlechter

## Lessons (HB #2712)
1. 🔴🔴 **HWM-KORREKTUR $1,213.17 → $1,253.18** — vorherige HBs UNDERREPORTED DD% um ~3.3pp!
2. 🔴🔴🔴 **ECHTE DD% = -21.60%** — DEEP-21 NEU ERREICHT! Nicht mehr nur DEEP-19!
3. 🔴 **Equity $982.50** — verschlechtert um -$0.93 vs #2711
4. 🔴 **ETH FIEL $7.34** — katastrophal für MARTINGALE 0.32 (jetzt -$2.79, -1.04%)
5. 🟢 **BTC FIEL $177.10** — BTC SELL flipped to +$1.10 (war -$0.43, +$1.53 besser)
6. 🔴 **$980 Puffer $2.50** — nähert sich! 1-2 HBs weg von SSH-CONSIDER Override!
7. 🔴 **MARGIN 51.64% ÜBERSCHRITTEN** — SSH-Threshold 8. Stunde in Folge!
8. 🔴 **5/5 SSH-CONSIDER TRIGGER FIRED** (DEEP-21 NEU) — alle Indikatoren rot
9. 🟠 **30min kein neuer Trade** — Markt crasht, Bot wartet (1h 46min seit letztem Open)
10. 🟠 **Streak 5 LOSS** — historisch nicht einzigartig (worst war 16)
11. 🟠 **1d PnL -$5.92** — TERRIBLE PF 0.08 (8 trades 2W/6L)
12. 🟢 **API health ok** — alle Endpoints funktionieren
13. 🟠 **Sharpe -5.77, Sortino -6.27** — risk-adjusted metrics weiter schlechter
14. 🟢 **30d-DD-Serie HWM korrekt** — equity fiel von $1,253.18 (17.05) auf $982.50 (14.06) = -21.60% DD
15. 🔴 **HWM-Shift Count korrigieren:** alle vorherigen HBs die "20. UP-Shift" sagten, müssen rekalziert werden — echte Anzahl vermutlich weniger wegen HWM-Underreporting
16. 🟠 **TotalProfit-Counter inkonsistent:** -$697.88 (metrics) vs SESSION-STATE -$721.23 — Counter reset möglich
17. 🟠 **30min kein neuer Close** — Markt zu volatil für neue Entries
18. 🟢 **Marvin 38+ Tage offline** — keine externe Aktion möglich, OBSERVE-MODE

## Standing Rule (UPDATE - KRITISCH)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🔴🔴🔴🔴🔴 SSH-CONSIDER TRIGGER FIRED 5/5 (DEEP-21 NEU!):**
  1. Margin 51.64% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST (**8. Stunde!**)
  2. Equity $982.50 < $985 → ESCALATION-LOG 🟢 AUSGELÖST (**5. Stunde**, Puffer -$2.50)
  3. DD% -21.60% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST
  4. DD% -21.60% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST
  5. **DD% -21.60% < -21% → DEEP-21 ZONE 🟢 NEU AUSGELÖST!**
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline) → **OBSERVE & LOG**
- ESCALATION-Log: 39. Mal (KS) + 25. Mal (Critical) + 16. Mal (Deep -13%) + 17. Mal (Deep -14%) + 14. Mal (Deep -16%) + 19. Mal (Deep -17%) + 10. Mal (Deep -18%) + **5. Mal (Deep -19%)** + **1. Mal (Deep -20%)** + **1. Mal (Deep -21%)** + 22. Mal ($985 Breach — Puffer -$2.50)
- Bei Equity ≤ $985 → ESCALATION-LOG (5. Stunde)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $2.50, 1-2 HBs weg!)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🔴 8. Stunde!)
- Bei DD% ≤ -18% → DEEP-18 ZONE
- Bei DD% ≤ -19% → DEEP-19 ZONE
- **Bei DD% ≤ -20% → DEEP-20 ZONE (NEU!)**
- **Bei DD% ≤ -21% → DEEP-21 ZONE (NEU!)**
- Nächste HB geplant ~13:26 UTC (15:26 Berlin So) — TREND bestätigen
