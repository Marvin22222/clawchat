# Heartbeat #2677 — 2026-06-13 14:56 UTC (16:56 Berlin Sa)

**Status:** 🔴🔴🔴 **CRITICAL — $985 TRIGGER BREACH HÄLT AN! Equity $984.85!**

## Quick Numbers (via /api/risk/summary — OFFIZIELL)
- **Equity:** $984.85 (-$0.06 vs #2676: $986.45, vs $984.14 Low 12.06.)
- **Balance:** $988.31
- **Total Unrl:** -$3.46 (ETH +$0.23, BTC -$3.69)
- **DD:** -$209.96 (**-17.57%**) ← offiziell via /api/risk/summary
- **HWM:** $1,194.81 (vs $1,190.34 #2676 → **+$4.47 NEUE KORREKTUR!**)
- **Max DD 30d:** -$210.67 (-17.63%) @ 2026-06-12, equity $984.14
- **KS-Trigger:** $1,034.23 (Equity $49.38 drunter)
- **$985 Trigger:** **IMMER NOCH BREACHED** (-$0.15)
- **$980 Puffer:** $4.85 (SSH-CONSIDER knapp)
- **Free Margin:** 58.24%
- **Margin Util:** 41.76%

## Open Positions (via /api/open-trades)
| # | Symbol | Dir | PnL | % | Entry | Current | Notional | Alter |
|---|---|---|---|---|---|---|---|---|
| 1 | ETHUSD | BUY | +$0.23 | +0.21% | 1676.11 | 1679.10 | $216.73 | ~30h |
| 2 | BTCUSD | SELL | -$3.69 | -1.01% | 63841.75 | 64185.00 | $738.25 | ~3h16min |

## 2d Closed Trades
- 24 trades, 7W/17L, WR 29.2%, PF 0.69
- Total: -$20.01
- Best: AMZN +$11.96 (11.06)
- Worst: AAPL -$13.75 (12.06)

## All-Time
- 1323 trades (via /api/metrics), WR 39.6%, PF 0.80
- totalProfit: -$570.87 (vs Overview -$531.28 — Daten-Drift)
- Realized Total: -$1542.04 (2262 trades via /api/overview)
- bestTrade: $24.85, worstTrade: -$19.60
- Win Streak Best: 6, Worst Loss Streak: 16
- Current Streak: 1 win

## Risk Metrics
- Sharpe: -4.61
- Sortino: -5.32
- Calmar: -4.49
- Std Dev Daily: 2.14%
- Downside Dev: 1.85%
- Avg Risk/Trade: 0.42%
- Max Risk/Trade: 2.51%

## 30d Drawdown Series (via /api/risk/summary)
- 2026-06-12 (max): -17.63%, equity $984.14 (TIEF)
- 2026-06-13 (now): -17.57%, equity $984.85
- Recovery von Tief: +$0.71 (win streak 1)

## Beobachtungen
1. **Equity stabilisiert sich** knapp über 12.06. Tief ($984.14 → $984.85, +$0.71)
2. **HWM KORRIGIERT WEITER**: $1,190.34 → $1,194.81 (+$4.47) — 9. KORREKTUR!
3. **BTC SELL** leicht verschlechtert von -$3.66 auf -$3.69
4. **ETH BUY** minimal runter von +$0.24 auf +$0.23
5. **DD >-17.5%** — neue kritische Schwelle
6. **$980 Puffer** $4.85 (vs $4.91 #2674) — schrumpft weiter
7. **Realized Total PnL**: -$1,542.04 über 2262 trades (via /api/overview)

## HWM Korrekturen (kumuliert)
- #2669 → #2677: $1,159.57 → $1,194.81 (Δ +$35.24 über 8 HBs!)
- Korrekturen: -$19.01, -$0.50, -$12.47, +$14.61, +$6.94, +$32.01, +$9.19, +$4.47
- API Daten-Drift zwingt DD% Berechnung ständig zur Korrektur

## Action Items Status
- $985 TRIGGER BREACHED hält an → ESCALATION-LOG entry aktiv
- DD >-14%, >-17% → ESCALATION-LOG entry aktiv
- DD >-17.5% (NEU) → ESCALATION-LOG entry
- KS-Trigger verfehlt (Equity $49.38 drunter) — Bot ignoriert weiter
- SSH-CONSIDER bei Equity ≤$980 — Puffer $4.85 (NOCH nicht erreicht)
- 19. KS, 13. Critical, 5. Deep-13, 1. Deep-14, 1. $985-Breach, 1. Deep-17%

## Standing Rule
- Marvin 38+ Tage offline → KEIN Telegram-Notify
- Nächste HB ~16:00 UTC (18:00 Berlin Sa) — check 980 threshold
