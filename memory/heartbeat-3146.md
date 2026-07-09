# HB #3146 (19:26 UTC) — Bot rotiert auf 4 Pos, alle NEU heute

**Δ seit #3145 (30min):**
- Balance: $755.98 → **$758.11** (+$2.13) 🟢 leichte Erholung
- All-Time PnL: -$701.83 → **-$729.44** (-$27.61 BAD)
- WR: 39.1% → **39.0%** (leicht gefallen)
- Open Pos: 4 (von 7!) — Bot hat **3 Positionen geschlossen/gestoppt**

**🔄 Bot hat rotiert: 7 → 4 Positionen**
- ❌ MSTR (worst -7.50%) — geschlossen oder gestoppt
- ❌ TSLA (-3.51%) — geschlossen oder gestoppt
- ❌ AMD (+8.84%, von +12.41% reverted) — geschlossen oder gestoppt
- 🆕 4 NEUE Positionen heute eröffnet (alle BUY, 100% long)

**Aktuelle 4 Open Pos (alle Tag 1):**
| Symbol | Entry | Cur | PnL | % | Note |
|--------|-------|-----|-----|---|------|
| AMZN | 234.78 | 234.77 | -$0.18 | -0.15% | flat |
| NVDA | 202.95 | 201.32 | -$3.12 | -3.66% | ⚠️ worst, bearish |
| ETHUSD | 1648.93 | 1657.86 | +$1.02 | +0.86% | leicht grün |
| BTCUSD | 62273.50 | 62291.25 | -$0.01 | -0.02% | flat |
| **uPnL** | | | **-$2.29** | | |

**🚨 Equity-Reality:**
- Balance $758.11 → Equity ≈ $755.82 (mit -$2.29 uPnL)
- DD% **-24.19%** > 20% Auto-Stop (+4.19pp ÜBERSCHRITTEN)
- Auto-Stop CONDITION ERFUELLT seit 4+ Tagen
- **Auto-Stop-Mechanismus existiert IMMER NOCH NICHT im Code**

**🚨 Sicherheits-Status (unverändert):**
- GitHub PAT `ghp_qlBga...` hardcoded in 5 Repos + MEMORY.md (offen seit 18.06.2026, 5+ Tage)
- Token rotiert? **NEIN**
- Bei Marvin-Return: SOFORT ROTIEREN

**Decision:** HEARTBEAT_OK ✅ — Standing Rule (Marvin 40+ Tage offline)
- OBSERVE-MODE PFLICHT — kein Notify
- Bei Marvin-Return: 4 Prioritäten unverändert:
  1. **TP-Bug fixen** (AMD reverted ohne Close)
  2. **Auto-Stop implementieren** (DD% > 20% seit 4+ Tagen)
  3. **MSTR hard-blacklisten** (4/4 Loss)
  4. **GitHub PAT rotieren** (5 Repos exposed)

**Next HB:** #3147 in ~30min (19:56 UTC)
