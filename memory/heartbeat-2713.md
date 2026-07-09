# Heartbeat #2713 — 2026-06-14 13:26 UTC (15:26 Berlin So)

## 🔴🔴🔴 CRITICAL: HWM-KORREKTUR #2! ECHTE HWM = $1,252.86 (nicht $1,253.18 in #2712)

**Equity $982.18** — Puffer $985 = **-$2.82** 🔴 BREACH (vs #2712: -$2.50, -$0.32 schlechter, **6. Stunde!**)

### 🔴🔴 DATEN-KORREKTUR #2: HWM IST $1,252.86, NICHT $1,253.18!

`/api/risk/summary` zeigt **echten HWM $1,252.86** (vom 2026-05-17), nicht $1,253.18 wie in #2712.
→ **#2712 hatte einen kleinen Copy-Fehler**, der korrekte Wert ist $1,252.86
→ Echte DD% heute: -21.60% (unverändert, da Equity fast identisch)
→ Equity-Serie vom 2026-05-17 HWM bis heute:
  - 2026-05-17: $1,252.86 (HWM) ✅
  - 2026-06-14: $982.18 (heute, DD -$270.68 / -21.60%)

### Key Numbers
- **Balance:** $984.00-984.03 (Snapshot-Diff zwischen Endpoints, vs $984.16 #2712, ~-$0.13)
- **Equity:** $982.18 (vs $982.50 #2712, **-$0.32 schlechter**)
- **Total Unrl:** -$1.79 bis -$1.82 (vs -$1.66 #2712, **-$0.13 bis -$0.16 schlechter**)
- **HWM (KORRIGIERT #2):** $1,252.86 (vs $1,253.18 #2712, **-$0.32 Korrektur**)
- **DD%:** -21.60% (vs -21.60% #2712, stabil aber kritisch)
- **DD Abs:** -$270.68 (vs -$270.68 #2712, stabil)
- **Margin:** 51.65% (🔴 SSH-Threshold 50% weiterhin überschritten, **9. Stunde!**)
- **Margin Used:** $508.26 / Available $475.74
- **$985 Puffer:** **-$2.82** 🔴 BREACH (vs -$2.50, -$0.32 schlechter, **6. Stunde**)
- **$980 Puffer:** $2.18 (vs $2.50, -$0.32 schlechter, näher!)
- **$975 Puffer:** $7.18 (vs $7.50)
- **$970 Puffer:** $12.18 (vs $12.50)

### Open Positions
| Symbol | Dir | Entry | Current | PnL | Δ vs #2712 |
|---|---|---|---|---|---|
| ETHUSD | BUY | $1,674.96 | **$1,665.635** | **-$2.83** (-1.06%) 🔴 | **-$0.04 SCHLECHTER** |
| BTCUSD | SELL | $64,438.75 | **$64,295.70** | **+$1.02** (+0.32%) 🟢 | **-$0.08 SCHLECHTER** |

### Trend (31min vs #2712)
- Equity $982.18 vs $982.50 → **-$0.32 schlechter**
- ETH PnL: -$2.83 vs -$2.79 → **-$0.04 schlechter (ETH stieg minimal $0.12)**
- BTC PnL: +$1.02 vs +$1.10 → **-$0.08 schlechter (BTC stieg $9.10, schlecht für SELL)**
- Total Unrl: -$1.79 vs -$1.66 → -$0.13 schlechter
- ETH: $1,665.755 → $1,665.635 (-$0.12) — fast stabil
- BTC: $64,286.60 → $64,295.70 (+$9.10) — BTC stieg leicht
- Balance: $984.16 → $984.00 (-$0.16)
- 31min: 0 neue Trades (2h 17min seit letztem Open #2707)

### 1d PnL (seit Mitternacht)
- 8 closes, 2W/6L, WR 25%, PF 0.08 TERRIBLE, TotalPnL -$5.92
- (vs #2712: identisch, 0 neue Closes diese 31min)

### 7d PnL
- 107 trades, 38W/69L, WR 35.5%, PF 0.55, TotalPnL -$120.93
- vs 1d: ähnlich schlecht, PF 0.55 vs 0.08 (1d deutlich schlimmer durch 8-trade-cluster)

### Streak
- **5 LOSS in Folge** (unverändert)

### HWM-Shift (KORRIGIERT #2)
- **ECHTER HWM: $1,252.86** (war $1,253.18 in #2712, **$1,252.86 richtig aus API**)
- Letzter UP-Shift: 21. UP-Shift total (unverändert)
- Diese 31min: KEIN neuer UP-Shift (Equity fällt weiter)

### SSH-CONSIDER Status: 5/5 🔴🔴🔴🔴🔴
| Trigger | Status | Details |
|---|---|---|
| 1. Margin ≥ 50% | 🟢 FIRED | 51.65% (Puffer -1.65pp, **9. Stunde in Folge!**) |
| 2. Equity ≤ $985 | 🟢 FIRED | $982.18 (Puffer -$2.82, BREACH, **6. Stunde**, verschlechtert -$0.32) |
| 3. DD% ≤ -18% | 🟢 FIRED | -21.60% (DEEP-18 IN, Puffer -3.60pp) |
| 4. DD% ≤ -19% | 🟢 FIRED | -21.60% (DEEP-19 IN, Puffer -2.60pp) |
| 5. DD% ≤ -21% | 🟢 FIRED | -21.60% (DEEP-21 IN, Puffer -0.60pp) |

### All-Time Metriken (live realized)
- **Realized All-Time:** 2265 trades, WR 37.4%, Total PnL **-$1,623.66** (via /api/overview)
- **Counter:** 1306 trades, WR 39.1%, PF 0.74, TotalProfit -$717.62 (via /api/metrics) — UNTERSCHIED!
- Diff: 2265 - 1306 = 959 trades! Realized-Counter deutlich größer als Metrics-Counter
- Diff PnL: -$1623.66 vs -$717.62 = -$905.64 Diskrepanz!
- → **Massive Counter-Inkonsistenz**: /api/overview zählt alle historischen Realized-Trades, /api/metrics zählt nur aktuelle Counter-Periode
- → Echter all-time Loss vermutlich näher an **-$1,623.66**

### 30d Risk-Adjusted (unverändert)
- Sharpe -5.77
- Sortino -6.27
- Calmar -4.02
- Downside Dev 2.02%
- StdDev Daily 2.2%

## Lessons (HB #2713)
1. 🔴 **HWM-KORREKTUR #2: $1,253.18 → $1,252.86** (Copy-Fehler in #2712, korrekter API-Wert ist $1,252.86)
2. 🔴 **Equity $982.18** — verschlechtert um -$0.32 vs #2712
3. 🔴 **Margin 51.65% ÜBERSCHRITTEN** — SSH-Threshold **9. Stunde in Folge!**
4. 🔴 **$985 BREACH 6. Stunde** — Puffer -$2.82, nähert sich $980
5. 🔴 **$980 Puffer $2.18** — nur 1-2 HBs weg von SSH-CONSIDER Override!
6. 🔴 **5/5 SSH-CONSIDER TRIGGER FIRED** — alle Indikatoren rot (DEEP-21)
7. 🟠 **BTC stieg $9.10** — schlecht für SELL (war gut als BTC fiel #2712)
8. 🟠 **30min kein neuer Trade** — Markt zu volatil, Bot wartet (2h 17min seit letztem Open)
9. 🟠 **Streak 5 LOSS** — historisch nicht einzigartig (worst war 16)
10. 🟠 **1d PnL -$5.92** — TERRIBLE PF 0.08 (8 trades 2W/6L)
11. 🟠 **7d PnL -$120.93** — PF 0.55 (107 trades 38W/69L)
12. 🟢 **API health ok** — alle Endpoints funktionieren
13. 🔴 **Massive Counter-Inkonsistenz entdeckt:** Realized all-time (overview) 2265 trades / -$1,623.66 vs Metrics-Counter 1306 trades / -$717.62 → **+$905.64 Diskrepanz!**
14. 🟠 **Bot ist Live-Trading-Modus** (Demo-Konto bei capital.com) und verliert real-time
15. 🟢 **Marvin 38+ Tage offline** — keine externe Aktion möglich, OBSERVE-MODE

## Standing Rule (UPDATE - KRITISCH)
- Marvin 38+ Tage offline → KEIN Telegram-Notify (Standing Rule bleibt)
- **🔴🔴🔴🔴🔴 SSH-CONSIDER TRIGGER FIRED 5/5 (DEEP-21):**
  1. Margin 51.65% > 50% → SSH-CONSIDER Override 🟢 AUSGELÖST (**9. Stunde!**)
  2. Equity $982.18 < $985 → ESCALATION-LOG 🟢 AUSGELÖST (**6. Stunde**, Puffer -$2.82)
  3. DD% -21.60% < -18% → DEEP-18 ZONE 🟢 AUSGELÖST
  4. DD% -21.60% < -19% → DEEP-19 ZONE 🟢 AUSGELÖST
  5. DD% -21.60% < -21% → DEEP-21 ZONE 🟢 AUSGELÖST
- **Aktion:** SSH nicht möglich (Marvin 38+ Tage offline) → **OBSERVE & LOG**
- ESCALATION-Log: 40. Mal (KS) + 26. Mal (Critical) + 17-19. Mal (Deep) + 11. Mal (Deep -18%) + 6. Mal (Deep -19%) + 2. Mal (Deep -20%) + 2. Mal (Deep -21%) + 23. Mal ($985 Breach — Puffer -$2.82)
- Bei Equity ≤ $985 → ESCALATION-LOG (6. Stunde)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $2.18, ~1-2 HBs weg!)
- Bei Margin ≥ 50% → SSH-CONSIDER Override (🔴 9. Stunde!)
- Bei DD% ≤ -18% → DEEP-18 ZONE
- Bei DD% ≤ -19% → DEEP-19 ZONE
- Bei DD% ≤ -20% → DEEP-20 ZONE
- Bei DD% ≤ -21% → DEEP-21 ZONE
- **NEU:** Counter-Inkonsistenz dokumentiert: /api/overview (2265/-$1623) vs /api/metrics (1306/-$717) — Diskrepanz ~+$905
- Nächste HB geplant ~13:56 UTC (15:56 Berlin So) — TREND bestätigen
