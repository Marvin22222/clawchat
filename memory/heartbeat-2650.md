# HB #2650 (17:26 UTC / 19:26 Berlin Fr 12.06)

## 🟡 HWM-DD ~-9.83% (0.17pp Puffer zu Kill-Switch) — VERSCHLECHTERT um 0.06pp

### Status (vs #2649, 30min)
- **Balance:** $990.68 (vs $991.01, -$0.33)
- **Total Unrl:** -$0.62 (vs -$0.28, -$0.34 schlechter)
- **Equity (calc):** $990.06 (vs $990.73, -$0.67)
- **HWM-DD (calc):** -9.83% (vs -9.77%, -0.06pp)
- **HWM:** ~$1,098 (Kill-Switch @ -10% = $988.20)
- **Puffer zu KS:** 0.17pp / ~$1.86 (vs 0.23pp / $2.49)
- **Leverage:** ~0.46x (stabil)

### Open Positions (unverändert: 2)
| # | Symbol | Dir | Entry | Current | PnL | % | Alter |
|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,676.11 | $1,668.29 | -$0.97 | -0.90% | 8h06min |
| 2 | BTCUSD | BUY | $63,627.05 | $63,758.85 | +$0.35 | +0.29% | 8h00min |
| | | | | | **-$0.62** | | |

### Metriken (vs #2649)
- AT-PnL: -$459.76 (vs -$472.21, +$12.45 — Counter-Adjust!)
- AT-Counter: 1314T (vs 1317T, -3T = Cleanup/Recalc)
- WR: 40.3% (stabil)
- PF: 0.83 (stabil)
- Total Profit field refreshed: -$459.76 (war -$472.21)

### Keine neuen Closes seit #2649
- 70min ohne Trade-Closures
- Bot bleibt im Pause-Modus (gut)

### 🟡 Kill-Switch Watch (Puffer 0.17pp / $1.86)
- Trigger: Equity ≤ $988.20
- Aktueller Puffer: $1.86
- ETH @ $1,650 (Support): PnL ≈ -$3.42
  - Total Unrl: -$3.42 + BTC ~-$0.45 = -$3.87
  - Equity: $990.68 - $3.87 = $986.81 → HWM-DD -10.13% → **KS FEUERT** ⚠️
- ETH @ $1,660: PnL ≈ -$2.08
  - Equity ≈ $988.15 → HWM-DD -10.01% → **KS FEUERT** ⚠️ (knapp)
- ETH @ $1,670 (stabil): Total Unrl ≈ -$0.30
  - Equity ≈ $990.38 → HWM-DD -9.80% → Puffer 0.20pp
- ETH @ $1,680 (Recovery): PnL ≈ +$0.50
  - Equity ≈ $991.18 → HWM-DD -9.74% → Puffer 0.26pp

### BTC Status
- Entry $63,627, jetzt $63,758 (+0.21%)
- BTC $63,000: PnL ≈ -$2.38
  - Combined mit ETH $1,650: Total Unrl ≈ -$5.80
  - Equity: $984.88 → HWM-DD -10.32% → **KS FEUERT** ⚠️
- BTC $64,000: PnL ≈ +$1.42
  - Combined mit ETH $1,670: Total Unrl ≈ +$0.42
  - Equity: $991.10 → HWM-DD -9.75% → Puffer 0.25pp

### Status-Trend
- #2647 (15:00): HWM-DD -9.18%, Equity $997.24
- #2648 (16:26): HWM-DD -9.74%, Equity $991.08
- #2649 (16:56): HWM-DD -9.77%, Equity $990.73
- #2650 (17:26): HWM-DD -9.83%, Equity $990.06 ← WEITER SCHLECHTER
- Tempo: -$0.35/30min (#2649) → -$0.67/30min (#2650) → **BESCHLEUNIGT**

### Action Items
1. 🟡 HWM-DD ~-9.83% — 0.17pp Puffer zu KS ⚠️ KRITISCH
2. 🟡 ETH $1,650 oder BTC $63,000 = KS-Trigger Risiko
3. 🟢 Leverage 0.46x stabil
4. 🟢 Bot pausiert weiter, keine neuen Trades
5. 🟠 Bewegung beschleunigt: -$0.67 in 30min (war -$0.35)
6. 🟢 Kein Telegram (Marvin 38+ Tage offline, Standing Rule)

### Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- Bei Kill-Switch Trigger (-10% DD) → Auto-aktiv, alle Pos schließen
- Heartbeat läuft, ich beobachte

### Nächste HB geplant: ~17:56 UTC
