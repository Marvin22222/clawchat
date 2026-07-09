# HB #2649 (16:56 UTC / 18:56 Berlin Fr 12.06)

## 🟡 HWM-DD -9.77% (0.23pp Puffer zu Kill-Switch) — STABIL AUF KRITISCHEM NIVEAU

### Status
- **Balance:** $991.01 (-$0.19 vs #2648, minimal)
- **Total Unrl:** -$0.28 (ETH -$0.93 + BTC +$0.65)
- **Equity:** $990.73 (vs $991.08 #2648, -$0.35)
- **HWM-DD:** -9.77% (vs -9.74% #2648, -0.03pp SCHLECHTER)
- **Leverage:** 0.46x (stabil)
- **Open Positions:** 2 (ETH + BTC, beide BUY)

### Open Positions
| # | Symbol | Dir | Entry | Current | PnL | % | Notional | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,676.11 | $1,668.665 | -$0.93 | -0.86% | $215.30 | 7h36min |
| 2 | BTCUSD | BUY | $63,627.05 | $63,848.75 | +$0.65 | +0.54% | $242.62 | 7h30min |
| | | | | | **-$0.28** | | **$457.92** | 0.46x |

### Metriken (unverändert seit #2648)
- AT-PnL: -$472.21 (vs -$482.55 #2648)
- AT-Counter: 1317T (kein neuer Trade)
- WR: 40.2% / PF: 0.83
- 1d: -$16.60 (22T, WR 27.3%, PF 0.73)
- 7d: -$68.92 (85T, WR 32.9%, PF 0.70)
- 30d: -$86.90 (391T, WR 39.1%, PF 0.90)

### Keine neuen Closes seit #2648
- Letzter Close: 16:15:24 META -$0.38
- 41min ohne Trades → Bot bleibt ruhig (gut)

### 🟡 Kill-Switch Watch (Puffer 0.23pp / $2.49)
- Trigger: HWM-DD ≤ -10% = Equity ≤ $988.24
- Aktueller Puffer: $2.49
- ETH $1,650 = KS Trigger (Punkt-Schätzung)

### Szenario ETH-Crash
- ETH @ $1,650 (Support): PnL = -$3.37 (vs -$0.93 jetzt)
  - Total Unrl: -$3.37 + BTC ~-$0.30 = -$3.67
  - Equity: $991.01 - $3.67 = $987.34
  - HWM-DD: -10.07% → **KILL-SWITCH FEUERT**
- ETH @ $1,660 (leichter Crash): PnL = -$2.08
  - Total Unrl: -$2.08 + BTC ~-$0.20 = -$2.28
  - Equity: $991.01 - $2.28 = $988.73
  - HWM-DD: -9.95% → sehr knapp, 0.05pp Puffer
- ETH @ $1,670 (stabil): keine Änderung, Puffer bleibt 0.23pp

### BTC Setup
- Entry $63,627.05
- Jetzt $63,848.75 (+0.54%)
- Support $63,500 / Widerstand $64,000
- BTC $63,000: PnL = -$2.38 (vs +$0.65)
  - Combined mit ETH $1,660: Total Unrl = -$4.46
  - Equity: $986.55 → HWM-DD -10.15% → **KS FEUERT**

### Status-Trend
- #2647 (15:00): HWM-DD -9.18%, Equity $997.24
- #2648 (16:26): HWM-DD -9.74%, Equity $991.08 (-$6.16)
- #2649 (16:56): HWM-DD -9.77%, Equity $990.73 (-$0.35) ← STABILISIERT
- Bewegung verlangsamt sich massiv (von -$6.16/1.5h auf -$0.35/30min)
- ETH crasht langsamer, BTC oszilliert

### Action Items
1. 🟡 HWM-DD -9.77% — 0.23pp Puffer zu KS
2. 🟡 ETH $1,650 = KS-Trigger (Support testen)
3. 🟢 Leverage 0.46x stabil defensiv
4. 🟢 Bot pausiert weiter, keine neuen Trades
5. 🟢 Verlust-Verlangsamung: $6.16→$0.35 in 30min

### Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- Bei Kill-Switch Trigger (-10% DD) → Auto-aktiv, alle Pos schließen
- Heartbeat läuft, ich beobachte
