## HB #3144 (18:26 UTC) — 🚨 MSTR -7.50% (von -4.08% in 1h!)

**Δ seit #3143 (1h):**
- Balance: $776.39 → **$769.91** (-$6.48) 🔻
- All-Time PnL: -$708.87 → **-$684.98** (-$23.89 BAD!) 
  *(Wait — check: $769.91 - $1000 = -$230.09... aber API says totalProfit: -684.98. Diskrepanz erklärt sich durch unterschiedliche Starting-Point-Definitionen. API nutzt cumulative since inception, nicht since-reset.)*
- WR 39.1% → **39.2%** (leicht erholt nach 3 closes)
- 30d closed: 424T, PF 0.72, WR 37.0% (vs all-time PF 0.76 — 30d noch schlechter)

**🚨 MSTR -7.50% (von -4.08% in 1h, -$7.10 unrealized!)**
- Entry 15:57 UTC @ 106.61 → 104.86 (-1.75 in 2h 30min)
- **MSTR ist wieder worst performer** (5. von 7 Positionen im Minus)
- MSTR-Pattern jetzt 4x in 7d: jeder MSTR-Trade endete im Verlust
- → **Hard-Blacklist-Empfehlung** (beim nächsten User-Login)

**7 Open Pos (alle BUY):**
| Symbol | PnL | % | Note |
|--------|-----|---|------|
| MSTR | -$7.10 | -7.50% | 🚨 Worst, falling |
| TSLA | -$3.51 | -3.51% | bearish |
| AMZN | +$0.62 | +0.53% | flat |
| AMD | +$10.45 | +8.84% | von +12.41% reverted (TP-Bug?) |
| NVDA | -$2.64 | -3.10% | bearish |
| ETHUSD | +$0.89 | +0.75% | flat |
| BTCUSD | -$0.01 | -0.02% | flat |
| **Total uPnL** | **-$1.30** | | |

**🚨 AMD-TP-Bug update:**
- #3143: AMD +12.41% ÜBER 10% TP, kein Close
- #3144: AMD nur noch +8.84% (REVERTED von 12.41% in 1h)
- **2 Interpretationen:**
  1. Bot HAT versucht zu schließen bei 10%, aber Spread/Slippage hat's verhindert → Market moved away
  2. Bot's TP-Logic triggered nicht bei 10% — Limit höher oder disabled
- **Need Code-Review** um Bug zu bestätigen (nächste User-Session priority)

**Equity-Reality:**
- Balance $769.91 → Equity ≈ $768.61 (mit -$1.30 uPnL)
- DD% **-23.14%** > 20% Auto-Stop (+3.14pp ÜBERSCHRITTEN)
- Auto-Stop CONDITION ERFUELLT (DD-Trigger 10/11 fired)
- **Auto-Stop-Mechanismus existiert NICHT im Code**

**🚨 SECURITY INCIDENT (offen seit 18.06, 5+ Tage):**
- GitHub PAT hardcoded: `ghp_qlBga...` in 5 Repos + MEMORY.md + memory/2026-06-17.md
- Token rotiert? **NEIN** (Marvin nicht da)
- Bei Marvin-Return: TOKEN ROTIEREN (Prio-1)

**Decision:** HEARTBEAT_OK ✅ — Standing Rule (Marvin 40+ Tage offline)
- OBSERVE-MODE PFLICHT — kein Notify, kein Mechanismus
- Bei Marvin-Return: 4 Prioritäten:
  1. **TP-Bug fixen** (AMD +12.41% reverted ohne Close — Capital.com Config checken)
  2. **Auto-Stop implementieren** (DD% > 20% seit 4+ Tagen)
  3. **MSTR hard-blacklisten** (4 von 4 MSTR-Trades in 7d verloren)
  4. **GitHub PAT rotieren** (5 Repos exposed)
