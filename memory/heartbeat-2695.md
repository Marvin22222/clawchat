# Heartbeat #2695 — 2026-06-14 02:57 UTC

**Time:** 02:57 UTC (04:57 MESZ) — Marvin schläft (38+ Tage offline, kein Notify)

## Trading Bot (Capital.com)

- **Health:** ✅ OK
- **Balance:** $988.37 (unverändert vs HB 02:26 $988.07)
- **Equity:** **$986.40** (Balance $988.37 - Unrl $1.97) — **+$0.62 BESSER**
- **Open Positions:** 2

| # | Symbol | Dir | Entry | Current | PnL | % | Alter | Notiz |
|---|---|---|---|---|---|---|---|---|
| 1 | BTCUSD | SELL | $64,182.05 | **$64,470.25** | **-$2.33** | **-0.84%** | ~6h 50min | 🟢 BTC drift DOWN $59, SELL erholt |
| 2 | ETHUSD | BUY | $1,676.73 | $1,681.395 | **+$0.36** | **+0.39%** | ~6h 02min | 🟠 Peak +$0.88 verpasst, korrigiert |
| | | | | | **-$1.97** | | | |

- **All-Time:** 1317 trades · WR 39.0% · PF 0.77 · PnL **-$638.70** (vs -$628.60 #2694, -$10.10 SCHLECHTER)
- **7d:** unverändert
- **30d:** Sharpe -3.92, Sortino -4.62, Calmar -4.75 (vs -3.67/-4.36/-4.73 #2694, leicht schlechter)

## 🟠 KRITISCH: PUFFER-ENG ABER LEICHT ERHOLT

- **$985 Puffer: $1.40** (vs $0.78 #2694 → **+$0.62 BESSER**) 🟠
- **$980 Puffer: $6.40** (vs $5.78 #2694 → +$0.62)
- **10. HB in Folge ENG** — alle Pufferschwellen unter $5
- DD OFFIZIELL: **-16.63%** (HWM $1,183.15, Equity $986.40) — HWM UP-Shift macht appearance -0.43pp schlechter
- DEEP-16 ZONE stabil, Puffer zu DEEP-17 nur 0.37pp
- KS-Trigger: $1,064.84 → Equity $78.44 drunter

## Trigger-State
- 🟠 **$985 BREACH-IMMINENT** ($1.40 Puffer) — bei BTC SELL SL oder nächstem Verlust-Trade → Trigger
- 🟡 SSH-CONSIDER bei $980 ($6.40 Puffer)
- 🟢 Margin 32.27% stabil, kein SSH-CONSIDER nötig
- 🟢 Keine neuen Closed Trades (1317 = 1318 -1 stable, Recount)

## HWM-Recount
- 🟠 HWM $1,183.15 (vs $1,176.37 letzter Recount, +$6.78 UP-Korrektur, 14. UP-Shift)
- HWM-DD: -$196.75 / -16.63% (vs -$190.59 / -16.20% #2694)
- API Recount normalisiert Rolling-Window, HWM kumuliert: 14 UP, 3 DOWN

## Status
- Streak: 1 LOSS
- 🟢 BTC SELL -0.84% — erholt von -1.00% #2694
- 🟠 ETH BUY +0.39% — korrigiert von Peak +$0.88
- 🟢 Equity-Erholung: $986.40 (vs $985.78 #2694, +$0.62) — BTC SELL +$0.44 kompensiert ETH BUY -$0.12

## Action Items
1. 🟠 **$985 Puffer $1.40 — BESSER, aber 10. HB in Folge ENG, KRITISCH**
2. 🟢 BTC SELL erholt (-$2.33, von -$2.77) — BTC drift DOWN
3. 🟠 ETH BUY Peak verpasst — korrigiert von +$0.88 auf +$0.36
4. 🟢 Equity $986.40 stabilisiert, +$0.62 besser
5. 🟠 HWM UP-Shift +$6.78 — DD% appearance -0.43pp schlechter (HWM-Effekt)
6. 🟢 Margin stabil, kein SSH-CONSIDER
7. 🟢 30d Sharpe/Sortino leicht schlechter, PF 0.77 stabil

## Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ESCALATION-LOG: 28. Mal (KS) + 16. Mal (Critical) + 9. Mal (Deep -13%) + 10. Mal (Deep -14%) + 5. Mal (Deep -16%) + 9. Mal (Deep -17%) + 3. Mal (Deep -18%) + **10. Mal ($985 Breach-Eng)**
- Bei Equity ≤ $985 → ESCALATION-LOG (noch $1.40 drüber)
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $6.40)

## Lessons
1. **Equity +$0.62 besser** — BTC SELL +$0.44, ETH BUY -$0.12, Netto-Erholung
2. **BTC SELL -$2.33** — erholt von -$2.77, BTC drift DOWN $59 von $64,529 auf $64,470
3. **HWM-Recount +$6.78** — 14. UP-Shift, Window normalisiert sich weiter
4. **Puffer $1.40 unter $1.5** — kritisch, aber +$0.62 besser
5. **SSH-CONSIDER bleibt safe** — $980 noch $6.40 weg
6. **HWM-Inversion Effekt** — Real Equity +$0.62, aber DD% appearance -0.43pp schlechter
7. **Bot findet Floor** — Equity stabilisiert sich nahe $985-986
8. **6.8h ohne neue Trades** — Bot wartet, keine Volatilität getriggert
