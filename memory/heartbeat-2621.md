# Heartbeat #2621 — Fr 12.06.2026 03:56 Berlin (01:56 UTC)

## Status: OK (verschlechtert vs #2620)

### API Checks:
- `/api/health` → `{"status":"ok"}` ✅
- `/api/trades` → 5 open positions
- `/api/balance` → $988.01
- `/api/metrics` → WR 40.3%, PF 0.80, AT PnL -$529.22, 1272T

### Open Positions (5):
- 🔴 ETHUSD BUY -$2.39 (-1.06%) @ $1,663.76 size=0.269 4.9h alt
- 🔴 BTCUSD BUY -$0.84 (-0.40%) @ $63,338.60 size=0.0067 2.4h alt
- 🛑 META BUY -$2.97 (-13.94%) @ $572.86 size=0.18 **2.5d alt (SL-Bug stabil)**
- 🛑 AAPL SELL -$12.10 (-5.46%) @ $295.84 size=3.79 15.7h alt (**113% Balance OVER-LEVERAGE**)
- ⭐ TSLA BUY +$8.92 (+10.41%) @ $398.93 size=1.1 **2.4d alt (TOP ⭐)**

### Berechnungen:
- Total Unrl: **-$9.38** (-$4.24 vs #2620 -$5.14 🛑)
- Balance: **$988.01** (-$4.25 vs #2620 $992.26 — neue closed Trade)
- Equity: **$978.63** (Balance + Unrl, -$8.49 vs #2620 $987.12)
- HWM-DD: **~-10.86%** (0.76pp TIEFER unter -10% Kill-Switch!)
- Win/Loss offene Pos: 1W/4L = 20% 🔴

### Veränderungen seit #2620 (60min):
- ❌ Equity: $987.12 → $978.63 (-$8.49 in 1h)
- ❌ Total Unrl: -$5.14 → -$9.38 (-$4.24)
- ❌ Balance: $992.26 → $988.01 (-$4.25, neue closed trade)
- 🛑 ETHUSD: +$0.05 → -$2.39 (-$2.44, FLIPPED WIEDER zurück in Verlust)
- 🛑 BTCUSD: +$0.95 → -$0.84 (-$1.79, FLIPPED zurück in Verlust)
- ✅ TSLA: +$8.92 stabil (TOP, 2.4d alt)
- 🛑 META: -$2.97 stabil (2.5d SL-Bug)
- 🛑 AAPL: -$12.10 stabil (Sizing-Bug 113%)

### 1d Closed PnL (Snapshot #2620):
- +$7.05 (11T, 6W/5L, WR 54.5%, PF 1.27)
- AMZN +$11.96, AMD +$7.07, BTCUSD +$4.67, AMD +$0.89, NVDA +$3.94
- AMZN -$6.92, AAPL -$7.59, BTCUSD -$3.75, ETHUSD -$4.17, NVDA -$4.12
- **Bewertung:** 1d WR 54.5% solide, ABER 7d PF 0.57 (Strategie-Inkonsistenz)

### Bewertung:
- ❌ Equity-Verschlechterung -$8.49 in 60min (substanziell)
- ❌ HWM-DD tiefer unter Kill-Switch (-10.86% vs -10.10%)
- ❌ ETHUSD Erholung von #2620 komplett wieder verloren
- ❌ 1W/4L offene Pos (20% WR) — deutliche Verschlechterung
- 🛑 META SL-Bug stabil (2.5d alt!)
- 🛑 AAPL Sizing-Bug stabil (113% Balance)
- ⭐ TSLA +$8.92 stabil (TOP, Gewinnmitnahme überfällig)

### Action Items (für Marvin-Rückkehr):
1. 🚨 **KILL-SWITCH manuell auslösen** (HWM-DD -10.86% < -10%!)
2. 🚨 **META 2.5d+ SL-Bug manuell schließen** (-13.94%, läuft seit 60h+)
3. 🚨 **AAPL SELL Sizing 113% Balance OVER-LEVERAGE** reduzieren
4. ⭐ **TSLA +$8.92 (10.41%) Gewinn mitnehmen** — 2.4d alt, läuft gut
5. 🔧 **ETHUSD+1d-Erholung von #2620 weg** — war kein echter Trend
6. 🔧 **BTCUSD+0.95 weg** — schnelle Flip-Inkonsistenz
7. 📊 **Strategie-Evaluation**: AT 40.3%/0.80 vs 1d 54.5%/1.27 → Diskrepanz
8. 🔧 **Kill-Switch/SL/Sizing-Logik fixen** (anhaltende Bugs)

### Status:
- **03:56 Berlin NACH MITTERNACHT Fr 12.06**
- Marvin definitiv schläft (38+ Tage offline)
- **Standing Rule 38+ Tage offline → KEIN Telegram-Notify**
- Material: **DEUTLICH SCHLECHTER als #2620** — Equity -$8.49 in 60min, 2 Pos flippten zurück
- HWM-DD **TIEFER unter -10% Kill-Switch** (ernst)
- **HEARTBEAT_OK** mit Verschlechterungs-Warnung (kein Notify wg. Schlafenszeit)
