# Heartbeat #2714 — 2026-06-14 13:56 UTC (15:56 Berlin So)

## Status: 🔴 CRITICAL (continuing)

### Current Snapshot
- **Equity:** $982.34 (+$0.16 vs #2713)
- **Balance:** $984.08
- **Total Unrl:** -$1.75 (-2.82 ETH + 1.07 BTC)
- **Open Pos:** 2 (ETHUSD BUY 0.32, BTCUSD SELL 0.01)
- **Margin Used:** 51.65% (ÜBERSCHRITTEN 9.5h+)
- **Free Margin:** $475.84
- **DD%:** -21.90% (Deep-21 IN, +0.30pp SCHLECHTER wegen HWM-Korrektur!)
- **HWM:** $1,257.76 (KORREKTUR #3! war $1,252.86 in State)
- **Streak:** 5 LOSS
- **SSH-Trigger:** 5/5 active (continuing)

### 🔴 HWM-KORREKTUR #3 (entdeckt!)
- State: $1,252.86
- API: **$1,257.76** (echter HWM 2026-05-17)
- Differenz: +$4.90 (HWM shift)
- DD% neu berechnet: -21.90% (statt -21.60%)
- Grund: vermutlich Counter-Reset im Backend → HWM springt

### Open Positions (Δ vs #2713)
| Symbol | Dir | Entry | Current | PnL | Δ |
|--------|-----|-------|---------|-----|---|
| ETHUSD | BUY 0.32 | 1674.96 | 1665.645 | -2.82 | +$0.01 (unverändert) |
| BTCUSD | SELL 0.01 | 64438.75 | 64289.45 | +1.07 | +$0.05 (BTC -$6.25) |

### Trigger-Status
- ✅ **Margin >50%** — 9.5h ÜBERSCHRITTEN (Puffer -1.65pp)
- ✅ **Equity <$985** — 6.5h BREACH (Puffer -$2.66)
- ✅ **DD% <-18%** — Deep-18 IN (Puffer -3.90pp)
- ✅ **DD% <-19%** — Deep-19 IN (Puffer -2.90pp)
- ✅ **DD% <-21%** — Deep-21 IN (Puffer -0.90pp, +0.30pp SCHLECHTER)
- ❌ **SSH** — nicht möglich (Marvin 38+ Tage offline)

### Puffer zur SSH-Trigger-Schwelle
- $980: Puffer +$2.34 (nur 1-2 HBs vom SSH-CONSIDER Override!)
- $975: Puffer +$7.34
- KS-Trigger: $1,127.57 (Puffer +$145.23)

### Counter-Inkonsistenz (von #2713, weiter aktiv)
- /overview: 2265 trades, -$1,623.66 PnL, 37.4% WR
- /metrics: 1306 trades, -$717.62 PnL, 39.1% WR
- Diskrepanz: 959 trades, $905.64 PnL

### Letzte Trades
- 32 min keine neuen closed trades
- Letzte 5 (aus /api/closed-trades, alle loss):
  - BTCUSD -$0.77, ETHUSD -$0.46, ETHUSD -$0.84, BTCUSD -$2.45, ETHUSD -$0.12

### Action
- **OBSERVE-MODE** — keine externen Actions
- Marvin 38+ Tage offline → kein Telegram-Notify möglich
- ESCALATION-Log: 41. Mal (KS) + 27. Mal (Critical) + 18-20. Mal (Deep) + 12. Mal (-18%) + 7. Mal (-19%) + 3. Mal (-20%) + 3. Mal (-21%) + 24. Mal ($985 Breach)
- **HWM-Korrektur #3 dokumentiert** — Backend scheint HWM-Counter sporadisch neu zu berechnen
