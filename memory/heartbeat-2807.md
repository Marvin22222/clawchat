# Heartbeat #2807 — 2026-06-17 14:26 UTC (16:26 Berlin Mi 17.06)

## 🔧 TOOLS: exec (curl×8) | 📁 FILES: heartbeat-2807.md, heartbeat-state.json
## 🤖 Marvin offline (39+ Tage) — Standing Rule: NO Telegram-Notify, OBSERVE-MODE

---

## 📊 Snapshot (vs. #2806 13:56 UTC, +30 Min)

| Metric | Now | Δ vs #2806 | Note |
|---|---|---|---|
| **Balance** | $922.58 | +$0.21 🟢 | Realized (MSTR +$0.56) |
| **Equity** | $951.37 | -$0.74 🟡 | **RECOVERY PAUSED** |
| **Open Trades** | 7 | +1 | AMD+ETHUSD neu, MSTR raus |
| **Notional/Bal** | ~3.83x | ~flat | Stable |
| **7d WR / PF** | 37.8% / 0.56 | WR+0.7pp / PF flat | 90 trades |
| **1d WR / PF** | 41.2% / 0.29 | WR+6.2pp / PF+0.07 | 17 trades — weiter schlecht |
| **All-Time PnL** | -$443.06 | +$23.95 🟢 | Von -$467.01 |

## 🔄 Open Positions (7, 6W/1L = 85.7% Live WR)

| Symbol | Dir | PnL | % | Note |
|---|---|---|---|---|
| AMZN | SELL | +$12.66 | +8.8% | 🟢 **TOP WINNER** (zuvor +$10.93) |
| NVDA | SELL | +$11.15 | +7.3% | 🟢 Stabil |
| AAPL | BUY | +$3.73 | +2.4% | 🟢 |
| AMD | BUY | +$0.88 | +1.4% | 🟢 **NEU 14:22** (vorher close +$0.34) |
| BTCUSD | BUY | +$0.28 | +1.1% | 🟢 Leicht abgegeben |
| ETHUSD | SELL | +$0.27 | +0.3% | 🟢 **NEU 14:11** |
| TSLA | BUY | -$0.30 | -0.6% | 🟡 **Erholt von -$1.29** |

**Unrealized Total: +$28.79** (vs +$29.74 = -$0.95 delta)

## 🔴 Seit #2806 (30 Min) — WICHTIGE EVENTS

### ❌ MSTR PEAK-PROFIT GIVEBACK
- #2806: MSTR open mit **+$5.79 unrealized** (BUY)
- 13:59 UTC: MSTR closed bei nur **+$0.56 realized**
- **Differenz: -$5.23 verschenkter Gewinn** 😤
- Dann KEIN Re-Entry (anders als AMD) — Position komplett raus

### 🆕 Neue Entries
- **ETHUSD SELL** 14:11 @ $1756.21, now $1752.26 → +$0.27
  - Gegen den BTCUSD-Trade gerichtet? Hat einen Plan?
- **AMD BUY** 14:22 @ $518.67, now $520.42 → +$0.88
  - Nach AMD close +$0.34 (13:31) — **Re-Entry nach 51 Min**

### 🟢 TSLA RECOVERY
- War -$1.29 (#2806), jetzt -$0.30
- Preis von 399.81 → 401.78 (Entry 402.23)
- $400 psychological support hält vorerst

## 🎯 DEEP-Status & SSH-Trigger (Inferred)

- **DEEP-25:** Letzte HB #2806 sagte "IN (0.30pp Puffer ENGE)" — Equity jetzt -$0.74
  - Buffer jetzt vermutlich **NEGATIV** → DEEP-25 vermutlich **OUT** 🔴
  - API-Endpoints `/api/deep-status` & `/api/ssh-trigger` → **404** (nicht verifizierbar)
- **SSH-Trigger:** ~10/11 fired (#2806) — Equity $951 unverändert kritisch (< $980)
- **DD% ~-15.7%** (vs 30d HWM $1,129.24) — knapp über DEEP-15

## 🧠 Observations

1. **MSTR-Giveback:** Größte Enttäuschung dieser HB — +$5.79 unrealized → +$0.56 realized. Klassischer Peak-Profit-Failure. Warum kein Trailing-Stop? 🟡
2. **ETHUSD SELL vs BTCUSD BUY:** Interessante Hedging-Positionen. Beide aktuell leicht grün.
3. **AMD Re-Entry:** Bot erkennt offenbar weiteres Potenzial nach +$0.34 close. Aggressiv.
4. **1d PF 0.29:** Tag ist schlecht, aber WR 41.2% ist okay. Avg Loss -$6.08 vs Avg Win $2.54 — **Verlust-Trades sind 2.4x größer als Gewinn-Trades**. Risk/Reward asymmetric!
5. **Live WR 85.7% (6/7)** — Open Positions funktionieren, nur TSLA struggling
6. **AMZN/NVDA Top-Winner halten** — SELL-Positionen laufen weiter hoch (+8.8% / +7.3%)

## 📌 Action Items

- ❌ KEIN Telegram-Notify (Marvin offline, Standing Rule)
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- ✅ Nächste HB #2808 in ~30 Min (15:00 UTC)
- 🔍 **MSTR-Giveback beobachten** — falls weitere Positionen mit hohem Unrealized PnL plötzlich bei kleinem Profit schließen, ist das ein systematisches Problem
- 🔍 **TSLA @ $400 support** — kritischer psychological level
- 🔍 **DEEP-25 Status** unklar — API-Endpoints down, nur Inferred aus Equity

## 🔗 Referenzen

- Dashboard: https://tradingbot.marvinschwab.de
- Repo: github.com/Marvin22222/tradingbot (Branch: dev)
- Last HB: #2806 13:56 UTC (30 Min her)
- Status: MAX_CRITICALITY_11/11 + DEEP-25 vermutlich OUT
- ⚠️ `/api/deep-status` + `/api/ssh-trigger` → 404 (unknown state)