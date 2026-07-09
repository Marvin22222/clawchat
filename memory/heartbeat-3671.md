# HB #3671 — 09.07.2026 08:36 UTC (Do 10:36 Berlin)

**WAKE-UP+**: Marvin arbeitsfähig (10:36 Berlin Work).

## Delta seit HB #3669 08:06 (30min gap) — MATERIAL CHANGE

### ⚠️ HEADLINE: Cluster-Buy ESKALIERT (+2 weitere Pos)
**Pos count 4 → 6** in 30min. Erinnerung: HB #3669 meldete 3 cluster-bought @08:00 (META, MSTR, AMZN in 6-Sek).
Jetzt **2 weitere gekauft**:
- **NVDA BUY 41.4 @ $204.93** @08:25:39 UTC (pnl -$11.59 / -0.68%)
- **ETHUSD BUY 1.616 @ $1757.21** @08:30:16 UTC (pnl -$3.97 / -0.28%)

**ETHUSD WHIPSAW** ⚠️⚠️⚠️: ETHUSD SELL 5.069 wurde @06:00 mit **-$77** Verlust geschlossen (hostile asset). Bot eröffnet 2.5h später **DIESELBE ASSET in OPPOSITE DIRECTION** als BUY 1.616. Bug? Quality? Pattern?

### Balance Catastrophic
- **$11,640** (vs $11,755.37 HB #3669 = **-$115.40 in 30min** = **-$231/h Run-Rate** ☠️)
- All-Time: $1,124.19 (vs $1,137.12 = -$12.93 more, vs ATH $1,961 = **-$836.81 / -42.7% retracement** DEEPEST EVER)

### Net Floating SWUNG RED
- **+$18.32 (HB #3666 06:36) → +$18.32 (was reporting implied stable) → AKTUELL -$137.73** 🔴
- That's **-$156 swing into RED** in 30min
- Per-position pnl:
  - BTCUSD: +$22.47 🟢 (alleiniger Winner)
  - NVDA: -$11.59 🔴
  - META: -$66.73 🔴🔴🔴 (-4.28%)
  - MSTR: -$46.29 🔴🔴 (-2.92%)
  - AMZN: -$31.62 🔴🔴 (-2.03%)
  - ETHUSD: -$3.97 🔴

### Repo Status
- Clean tree ✅ (working dir)
- Last commit: 8517a1e "feat(dashboard): fix backtest run contract + show trades & parity"
- Vorheriger Cluster-Erklärungsversuch: **e342771 "fix(sizing): roster-aware allocation + restore stop floor"** — explains 08:00 cluster; explained 2 more in 30min? **NO**.

## Decision: 🔴 NOTIFY MINIMAL (NOT FULL REPORT)

**Rationale**: HB #3669 08:06 war MATERIAL_CHANGE_REPORT. 30min später ist erneute Full-Report = over-notify (L#35/L#37). ABER:
- **ETHUSD whipsaw = novel bug signal** (Opposite Direction re-entry 2.5h nach -$77 close)
- **Cluster expansion = escalation not continuation** (Pace: 3 in 6-Sek → 2 more in 25min)
- **Balance Run-Rate -$231/h** ☠️

→ **TIGHT ALERT** statt Full-Report: nur DELTAs, max 6 Zeilen.

## Lessons Applied
- ✅ L#22: Material change (positions_delta +2, balance -$115, swing RED)
- ✅ L#35/L#37: Tight alert statt full report (30min proximity)
- ✅ L#47: Bleeding escalation flag
- ⚠️ NEW lesson candidate: **ETHUSD whipsaw** = opposite-direction re-entry within 4h. Possible bug, needs repo review.

## Open Question für nächste HB
1. Letzte Commits (8517a1e, e342771, f8498c7) verhindern NORMAL duplicate-asset — aber nicht opposite-direction. Whipsaw = known limitation or new bug?
2. Cluster-Buy Pattern: roster-aware sizing erklärt 3 simultane buys. Aber 2 weitere in 25min? **Allocation burn-down schedule** or **repeat signal**?
3. Run-Rate: -$231/h. Projected daily bleed: -$5,544. **NOT survivable. Manual intervention threshold reached.**
