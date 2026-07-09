# Heartbeat #2626 — 2026-06-12 04:56 UTC (06:56 Berlin Fr 12.06 FRÜH)

## Status: 🟢 RECOVERY SETZT SICH FORT! ETH+BTC GRÜN!

## Health Check
- ✅ `https://tradingbot.marvinschwab.de/api/health` → `{"service":"trading-bot-api","status":"ok"}`
- ✅ `/api/trades` → 5 offene Positionen
- ✅ `/api/metrics` → AT-Counter 1275T, WR 40.4%, PF 0.80
- ✅ `/api/balance` → $992.30

## Key Metrics (vs #2625)
| Metric | #2626 | #2625 | Delta |
|---|---|---|---|
| **Balance** | $992.30 | $990.07 | **+$2.23** ✅ |
| **Equity** | $987.21 | $982.78 | **+$4.43** ✅ |
| **Total Unrl** | -$5.09 | -$7.29 | **+$2.20** ✅ |
| **HWM-DD** | -10.10% | -10.49% | **+0.40pp** ✅ |
| **Live-WR** | 40% (2W/3L) | 20% (1W/4L) | **+20pp** ✅ |
| **AT-Counter** | 1275T | 1275T | stabil |
| **AT-PnL** | -$526.08 | -$525.50 | -$0.58 |
| **WR (AT)** | 40.4% | 40.4% | stabil |
| **PF (AT)** | 0.80 | 0.80 | stabil |
| **1d PnL** | +$7.05 | +$7.05 | stabil (kein neuer Close) |
| **Puffer zu $878.40** | $108.81 | $104.38 | **+$4.43** ✅ |

## Open Positions (5) — 2W/3L = 40% Live-WR ✅
| Symbol | Direction | Entry | Current | PnL | % | Alter | Status |
|---|---|---|---|---|---|---|---|
| **ETHUSD** | BUY | $1,673.16 | $1,675.325 | **+$0.30** | +0.13% | ~7h50min | 🟢 **FLIPPED GRÜN!** |
| **META** | BUY | $591.86 | $572.855 | -$2.97 | -13.94% | **~63h+** | 🛑🛑🛑 SL-Bug persistent |
| **AAPL** | SELL | $292.25 | $295.84 | **-$12.09** | -5.46% | ~18h+ | 🔴🔴🔴 **113.4% Balance Sizing-Bug** |
| **TSLA** | BUY | $389.42 | $398.925 | **+$8.92** | +10.41% | ~59h+ | ⭐⭐⭐ TOP, 7. HB grün |
| **BTCUSD** | BUY | $63,457.95 | $63,613.30 | **+$0.75** | +0.35% | ~5h+ | 🟢 **FLIPPED GRÜN!** |

## 🟢🟡🔴 Befunde
1. 🟢 **HWM-DD -10.10%** (+0.40pp BESSER, Recovery setzt sich fort, 0.10pp unter -10% Kill-Switch)
2. 🟢 **Balance $992.30** (+$2.23)
3. 🟢 **Total Unrl -$5.09** (+$2.20)
4. 🟢 **Equity $987.21** (+$4.43)
5. 🟢 **ETHUSD flippt GRÜN** (-$0.83 → +$0.30, +$1.13)
6. 🟢 **BTCUSD flippt GRÜN** (-$0.32 → +$0.75, +$1.07)
7. 🟢 **Live-WR 20% → 40%** (2W/3L, +20pp)
8. 🟡 **META -$2.97 stabil** (63h+ SL-Bug)
9. 🟡 **AAPL -$12.09 stabil** (113.4% Sizing-Bug)
10. ⭐ **TSLA +$8.92 stabil** (TOP, 59h+ alt, 7. HB grün)

## ⚠️ Critical Issues (PFLICHT für Marvin-Rückkehr)
- 🔴 **HWM-DD -10.10%** unter -10% Kill-Switch (0.10pp drunter, kritisch nah)
- 🛑 **META -$2.97** seit 63h+ mit SL-Bug
- 🔴 **AAPL SELL -$12.09** mit 113.4% Sizing-Bug ($1121 notional auf $992 Balance)
- 🟡 **TSLA +$8.92** offen — Trade-Cycle abschließen?

## Trade-Bot Activity
- Kein neuer Close seit #2624
- ETHUSD/BTCUSD geflippt von rot nach grün
- META/AAPL stabil (negativ)

## Decision
- **HEARTBEAT_OK** — Marvin schläft (06:56 Berlin FRÜH)
- Standing Rule 38+ Tage offline → **KEIN Telegram-Notify**
- Recovery setzt sich 3. HB in Folge fort (#2624→#2625→#2626, +0.59pp gesamt)
- Bei weiterer Erholung könnte HWM-DD in den nächsten Stunden ÜBER -10% klettern
