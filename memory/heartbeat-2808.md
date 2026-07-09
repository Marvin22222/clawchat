# Heartbeat 2808 — 2026-06-17 15:26 UTC

## Trading Bot Status

**Balance:** $924.13 (+$1.55 seit HB#2807)
**Equity:** ~$959.05 (Balance $924.13 + Open unrealized ~$34.92)
**Open Trades:** 7 (unverändert in Anzahl, aber Komposition verändert)
**All-Time PnL:** -$443 (kumulativ weiter im Minus)

## Delta seit HB#2807 (1h)

| | HB#2807 (14:26) | HB#2808 (15:26) |
|---|---|---|
| Balance | $922.58 | $924.13 (+$1.55) |
| Open Trades | 7 | 7 |
| Closed 1d | 16 | **17** (+1) |
| Closed 1d PnL | -$42.99 | **-$56.34** (-$13.35 WORSENED) |
| Closed 1d PF | 0.29 | **0.13** (WORSENED) |
| Closed 1d WR | 41.2% | **35.3%** (WORSENED) |

## Neue Closed 1d:
- AAPL -$4.11 (15:11 UTC) — **NEU, Loss**

## Neue Open Positions:
- MSTR BUY +$1.38 (15:22 UTC, entry 122.58) — **RE-ENTRY nach Peak-Profit-Giveback**
  - Letzter MSTR Close: +$0.56 (war +$5.79 unrealized!)
  - **Muster:** Bot jagt denselben Symbol immer wieder — gibt Gewinne ab, re-entryt, wieder gibt's Giveback

## Open Unrealized (live):
| Symbol | Dir | Entry | Current | PnL | % |
|---|---|---|---|---|---|
| AMZN | SELL | 247.14 | 240.225 | +$17.14 | +11.96% |
| NVDA | SELL | 211.45 | 206.225 | +$16.06 | +10.55% |
| AMD | BUY | 518.67 | 523.755 | +$2.60 | +4.04% |
| MSTR | BUY | 122.58 | 122.94 | +$1.38 | +0.99% |
| BTCUSD | BUY | 64681.5 | 65336.7 | +$0.43 | +1.66% |
| ETHUSD | SELL | 1756.21 | 1762.685 | -$0.63 | -0.72% |
| TSLA | BUY | 402.23 | 398.36 | -$2.06 | -4.27% |

**Total Open Unrealized:** ~+$34.92

## 7d Metriken:
- 90 Trades, -$128.10, WR 36.7%, PF 0.54
- Avg Loss -$4.85 vs Avg Win $4.49 (Losses schlimmer als Wins!)

## 🚨 KRITISCH — STATUS-VERSCHLECHTERUNG

**1d PF von 0.29 → 0.13** — dramatischer Einbruch in 1 Stunde
- 6 Winners / 11 Losers (asymmetrisches Loss-Profil)
- Avg Loss -$5.90 vs Avg Win $1.43 → **Avg Loss ist 4x größer als Avg Win!**
- Worst Trade heute: -$12.23

**Pattern:** Bot macht kleine Wins, kassiert aber große Losses. Risk/Reward komplett broken.

## MSTR Pattern Tracking
- Letzter Close: +$0.56 (war +$5.79 unrealized) → -$5.23 Giveback
- Re-Entry: BUY @ 122.58 (15:22 UTC)
- **Muster:** Bot steigt bei MSTR immer auf dem Peak aus und kauft dann teurer wieder

## Standing Rules (unverändert)
- ❌ Kein Telegram-Notify (Marvin 39 Tage offline)
- 🔇 Quiet Window: false (aber keine Notify)
- 📊 Update nur State + Memory

## Action Items
- ⚠️ 1d PF 0.13 ist **kritisch** — bisher schlechtester 1d-Wert in Tracking
- 📝 Trading-Strategie systematisch am Verlieren — Asymmetrie ist das Kernproblem
- 🔄 Empfehlung bei Marvin-Rückkehr: **Strategie komplett re-evaluieren**, nicht nur Parameter tunen

---

**Heartbeat #2808 | 2026-06-17 15:26 UTC | Marvin offline (39d) | RECOVERY PAUSED, jetzt noch schlechter**