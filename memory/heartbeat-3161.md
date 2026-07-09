# HB #3161 (07:26 UTC = 09:26 Berlin) — Morning Observe

**Δ seit #3160 (05:26 UTC, 2h):**
- Balance: $756.97 → **$756.89** (-$0.08) ⚪ flat
- All-Time PnL (metrics): -$767.09
- Total Trades: 1305 (1303 → 1305 = +2 Closes)
- WR: 38.7% (leicht +0.1)
- PF: 0.73 (unverändert)

**Aktuelle 4 Open Pos (alle Tag 2, alle BUY — Long-Bias unverändert):**
| Symbol | PnL | % | vs HB #3160 |
|--------|-----|---|-------------|
| AMZN | -$2.86 | -2.44% | stabil |
| NVDA | -$3.90 | -4.58% | stabil |
| ETHUSD | +$2.78 | +2.34% | +2.64 → +2.78 🟢 +0.12pp |
| BTCUSD | +$0.52 | +0.93% | +0.77 → +0.52 🔴 -0.25pp (BTC Pullback) |
| **uPnL** | **-$3.46** | | (war -$3.35) ⚪ -$0.11 |

**🚨 Equity-Reality (unverändert):**
- Balance $756.89 → Equity ≈ **$753.43** (mit -$3.46 uPnL)
- DD% **-24.66%** > 20% Auto-Stop (+4.66pp ÜBERSCHRITTEN)
- Auto-Stop CONDITION weiter erfüllt (Tag 6+)
- **Mechanismus existiert weiterhin NICHT** (kein Trading-Stop trotz -24.66% DD)

**Closed Trades 7d (zur Einordnung):**
- 62 trades, WR 35.5%, totalProfit -$145.07
- avgWin $4.49 vs avgLoss -$6.10 → **Risk/Reward ungünstig (1:1.36)**
- Profit Factor 7d: 0.41 (schwach)
- MSTR dominiert weiter (3x in aktuellen Tages-Closes: -10.11, -5.99, -5.64)

**🚨 Sicherheits-Status (unverändert seit 18.06.2026 = Tag 6+):**
- GitHub PAT `ghp_qlBga...` hardcoded in 5 Repos + MEMORY.md
- Token rotiert? **NEIN**
- Bei Marvin-Return: SOFORT ROTIEREN (Priorität #1)

**Decision:** HEARTBEAT_OK ✅ — Standing Rule (Marvin 40+ Tage offline) + Berlin 09:26 (Marvin wacht jetzt evtl. auf, aber OBSERVE-MODE bleibt)
- OBSERVE-MODE PFLICHT — kein Notify
- Bei Marvin-Return: 5 Prioritäten unverändert:
  1. **GitHub PAT rotieren** (SECURITY, 6+ Tage offen) ⚠️
  2. **Auto-Stop implementieren** (DD% > 20% seit 6+ Tagen)
  3. **MSTR hard-blacklisten** (5 trades/24h, 4/5 loss, -$33 CONFIRMED)
  4. **TP-Bug fixen** (META/AMD dokumentiert, NVDA in Vorstufe)
  5. **Long-Bias reduzieren** (alle 4 Pos BUY, kein Hedge)

**Next HB:** #3162 in ~30min (07:56 UTC)
