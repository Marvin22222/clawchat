# Heartbeat #2694 — 2026-06-14 02:26 UTC

**Time:** 02:26 UTC (04:26 MESZ) — Marvin schläft (38+ Tage offline, kein Notify)

## Trading Bot (Capital.com)

- **Health:** ✅ OK
- **Balance:** $988.07 (+$0.34 vs HB 01:26 $987.73)
- **Equity:** **$985.78** (Balance $988.07 - Unrl $2.29)
- **Open Positions:** 2

| # | Symbol | Dir | Entry | Current | PnL | % | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|
| 1 | BTCUSD | SELL | $64,182.05 | **$64,529.65** | **-$2.77** | **-1.00%** | ~6h 19min | 🟠 BTC drift UP, SELL unter Druck |
| 2 | ETHUSD | BUY | $1,676.73 | $1,682.745 | **+$0.48** | **+0.53%** | ~5h 31min | 🟢 erholt vom Peak-Verlust |
| | | | | | **-$2.29** | | | |

- **All-Time:** 1318 trades · WR 39.1% · PF 0.78 · PnL **-$628.60** (vs -$636.84 #2693, +$8.24 API-Recount)
- **7d:** PF 0.66 · WR 37.7% (unverändert)
- **30d:** Sharpe -3.67, Sortino -4.36, Calmar -4.73 (leicht schlechter)

## 🚨 KRITISCH: PUFFER-ENGSTE HB BISHER!

- **$985 Puffer: $0.78** (vs $2.73 #2693 → -$1.95 in 1h) 🔴
- **$980 Puffer: $5.78** (vs $6.73 #2693 → -$0.95)
- **10. HB in Folge ENG** — alle Pufferschwellen unter $5
- DD vermutlich **-16.27%** (HWM $1,176.37, Equity $985.78)
- DEEP-17 ZONE erreicht (DD -16.27%, Puffer 0.73pp)
- KS-Trigger: $1,058.73 → Equity $72.95 drunter

## Trigger-State
- 🔴 **$985 BREACH-IMMINENT** ($0.78 Puffer) — bei BTC SELL SL oder nächstem Verlust-Trade → Trigger
- 🟡 SSH-CONSIDER bei $980 ($5.78 Puffer)
- 🟢 Margin 32.25% stabil, kein SSH-CONSIDER nötig
- 🟢 3 neue Closed Trades seit #2693 (1315 → 1318)
  - Today 5 closed: ETH -$0.12, BTC +$0.47, ETH +$0.03, BTC -$1.78, BTC +$0.71 = -$0.69

## HWM-Recount
- 🟠 HWM $1,176.37 (vs $1,173.85 letzter Recount, +$2.52 UP-Korrektur, 14. UP-Shift)
- HWM-DD: -$190.59 / -16.20% (vs -$189.97 / -16.15% #2692)
- API Recount normalisiert Rolling-Window

## Status
- Streak: 1 LOSS
- 🔴 BTC SELL -1.00% — kritischster offener Trade
- 🟢 ETH BUY +$0.53% vorteilig
- 🟠 Equity-Drift: $985.78 (vs $987.73 #2693, -$1.95) — BTC treibt das nach unten

## Action Items
1. 🔴 **$985 Puffer $0.78 — NÄCHSTER SL/TRIGGER IMMINENT!**
2. 🔴 BTC SELL -1.00% unter kontinuierlichem UP-Drift, bald SL?
3. 🟠 Equity $985.78 unter DD-Tief der letzten HBs
4. 🟢 3 neue Closed Trades, AT-PnL +$8.24 verbessert (API-Recount)
5. 🟢 Margin stabil, kein SSH-CONSIDER

## Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ESCALATION-LOG: 28. Mal (KS) + 16. Mal (Critical) + 9. Mal (Deep -13%) + 10. Mal (Deep -14%) + 5. Mal (Deep -16%) + 9. Mal (Deep -17%) + 3. Mal (Deep -18%) + **10. Mal ($985 Breach-Eng)**
- Bei Equity ≤ $985 → ESCALATION-LOG (noch $0.78 drüber)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $5.78)

## Lessons
1. **Equity-Drift $985.78** — kritischster Stand seit Wochen
2. **BTC SELL -1.00%** — BTC @ $64,529, von Entry $64,182 = +$347 UP-Drift
3. **HWM-Recount +$2.52** — 14. UP-Shift, Window normalisiert sich weiter
4. **Puffer $0.78 unter $1** — historisches Tief in den Heartbeats
5. **SSH-CONSIDER bleibt safe** — $980 noch $5.78 weg
