# HB #2667 — 06:26 UTC / 08:26 Berlin Sa 13.06.2026

> **TRENDWENDE BESTÄTIGT!** 2. -Delta in Folge (nach 4x +Delta). Equity $986.96 — fällt weiter Richtung $985-Trigger!

## Zahlen (vs #2666 vor 89min)

| Metrik | #2666 (04:57 UTC) | **#2667 (06:26 UTC)** | Δ |
|---|---|---|---|
| Balance | $989.23 | **$989.01** | -$0.22 |
| Total Unrl | -$1.82 | **-$2.05** | -$0.23 |
| ETH PnL | -$1.38 | **-$1.49** | -$0.11 |
| BTC PnL | -$0.44 | **-$0.56** | -$0.12 |
| **Equity** | $987.41 | **$986.96** | **-$0.45** |
| HWM-DD | -13.13% | **-13.14%** | -0.01pp |
| $985 Puffer | $2.41 | **$1.96** | -$0.45 ⚠️ |
| $980 Puffer | $7.41 | **$6.96** | -$0.45 |

## Key Befunde

1. 🟡 **TRENDWENDE BESTÄTIGT** — 2. -Delta in Folge nach 4x +Delta (#2662-#2665)
2. 🟡 **Equity $986.96** — fällt seit #2665 kontinuierlich (-$1.49 in 89min!)
3. 🔴🔴 **$985 Puffer $1.96** — 2. HB unter $3 Puffer, **TRIGGER NAHT!**
4. 🔴🔴🔴 **HWM-DD -13.14%** — 4. Mal in Folge -13%, Decision: SSH-Trigger bleibt $980
5. 🟡 **BTC -$37.70** in 89min, **ETH -$0.92** in 89min
6. 🟡 **ETH @ $1,663.665** — Support $1,650 nur $13.66 entfernt (0.82%)
7. 🟡 **BTC @ $63,480.90** — Support $63,000 nur $480.90 entfernt (0.76%)
8. 🟢 **2 Open Pos stabil** — keine Closes, Bot pausiert 20h+
9. 🟢 **0.46x Leverage** — kein Risiko
10. 🔴 **KS feuert NICHT** (12. Mal in Folge) — Bug bestätigt

## 30d/7d Recalc

- 30d: 402T, PnL **-$146.25** (vs -$139.34 #2666, -$6.91 schlechter)
- 30d: WR **37.6%** (vs 37.8%), PF **0.84** (vs 0.85)
- 7d: 87T, PnL **-$66.98**, WR **32.2%**, PF **0.71** ⚠️
- AT-Counter: **1315T** (vs 1313, +2 neue Trades)
- AT-PnL: **-$535.23** (vs -$529.79, -$5.44)
- AT WR: **39.8%** (vs 39.9%), PF **0.80** (vs 0.81)

## 2 Open Positions (BUY Crypto)

| # | Symbol | Dir | Entry | Current | PnL | % | Size | Notional | Alter |
|---|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | $1,676.11 | $1,663.665 | **-$1.49** | -1.38% | 0.129 | $214.61 | 17h06min |
| 2 | BTCUSD | BUY | $63,627.05 | $63,480.90 | **-$0.56** | -0.46% | 0.0038 | $241.23 | 17h00min |
| | | | | | **-$2.05** | | | **$455.84** | **0.46x** |

## DD-Tempo

- #2665 → #2666: -$1.04 (30min) — STREAK GEBROCHEN
- #2666 → #2667: -$0.45 (89min) — TRENDWENDE BESTÄTIGT
- **Rate: -$0.30/h** — wenn lineare Fortsetzung → $985 in ~6.5h
- 24h-Backtest: -$0.30/h × 24h = -$7.20 → würde $982.21 ergeben → **$980 SSH-TRIGGER überschritten!**
- ABER: Wochenende, dünner Handel, kein Crash-Szenario

## Crypto-Markt-Kontext (08:26 Berlin Sa)

- Wochenende + dünner Handel
- BTC -0.06% in 89min, ETH -0.06% → synchroner Pullback
- Keine katastrophalen Moves, eher schleichende Erosion
- Samstag Vormittag = normalerweise niedrige Volatilität
- Pullback könnte Korrektur vom Freitag-Close sein

## Action Items

1. 🔴🔴🔴 **$985 TRIGGER-NAHT** — Puffer $1.96 (0.20pp), 2. HB unter $3
2. 🔴🔴🔴 **KS MANUELL** (12. Mal) — feuert nicht bei -13% DD
3. 🔴🔴🔴 **HWM RECALC-UP-LOGIK** prüfen (Peak stabil)
4. 🔴🔴 **-13% Deep Trigger** (4. Mal) — Decision: SSH nur bei Equity ≤ $980
5. 🔴🔴 **TSLA SELL 90% Sizing Bug** bestätigt (+$10.19 close)
6. 🔴🔴 **AMZN SELL 57% Sizing Bug** bestätigt (+$7.59 close)
7. 🔴🔴 **AMD 5x in 1d Pattern** weiter beobachten
8. 🔴 **7d PF 0.71** — weekly trend down, AT-Verschlechterung
9. 🔴 **MANUAL CLOSE API** (für Self-Override)
10. 🟢 **ETH Support $1,650** — $13.66 entfernt
11. 🟢 **BTC Support $63,000** — $480.90 entfernt
12. 🟡 **TRENDWENDE-WATCH** — 2. -Delta in Folge, neuer Abwärtstrend

## Standing Rule

- Marvin 38+ Tage offline → KEIN Telegram-Notify
- ESCALATION-Log: 12. Mal (KS) + 10. Mal (Critical) + **4. Mal (Deep -13%)** + 0.20pp vor $985 + 0.71pp vor $980
- Bei Equity ≤ $985 → ESCALATION-LOG (Puffer $1.96) ⚠️⚠️
- Bei Equity ≤ $980 → SSH-CONSIDER Override (Puffer $6.96)
- Nächste HB geplant ~07:00 UTC (09:00 Berlin Sa) — TREND BESTÄTIGEN?
