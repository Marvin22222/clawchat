# Heartbeat #3263 — 2026-06-26 21:56 UTC

## 🔧 TOOLS: exec (curl tradingbot API), write (heartbeat-state.json)
## 📁 DATEIEN: heartbeat-state.json (update), heartbeat-3263.md (log)
## 🤖 AGENTS: none
## 📋 SKILLS: none

## Status: OBSERVE-MODE (Marvin 40+ Tage offline)

### Trading Bot Status
- **Health:** ✅ OK (75ms response)
- **Balance:** $773.35 (unverändert seit letztem HB)
- **Drawdown:** -22.67% (DD seit Peak)
- **Open Positions:** 0 (Bot FLAT)
- **Bot FLAT since:** 2026-06-24 15:14 UTC → **54.70 Stunden (2.28 Tage)**
- **API Endpoints:** Alle 200 OK ✅

### All-Time Metrics (1210 Trades)
- Total PnL: **-$611.28**
- Win Rate: **40.2%**
- Profit Factor: **0.77**
- Avg Win: $4.18 | Avg Loss: -$3.67
- Best Trade: +$27.38 | Worst Trade: -$22.50

### 7-Tage Performance ⚠️ SCHLECHT
- 43 Trades | WR **37.2%** | PF **0.48** | PnL **-$92.15**

#### Per-Symbol Breakdown (7d):
| Symbol  | Trades | WR    | PnL      |
|---------|--------|-------|----------|
| MSTR    | 8      | 0.0%  | -$60.09  | ⚠️ DISASTER
| NVDA    | 3      | 33.3% | -$19.95  |
| TSLA    | 6      | 50.0% | -$14.30  |
| AAPL    | 2      | 50.0% | -$7.84   |
| BTCUSD  | 8      | 25.0% | -$5.68   |
| META    | 2      | 50.0% | -$2.60   |
| AMD     | 4      | 50.0% | -$0.15   |
| AMZN    | 5      | 40.0% | +$4.85   |
| ETHUSD  | 5      | 80.0% | +$13.61  | ✅ ONLY WINNER

### Key Findings
- **MSTR komplett dysfunktional:** 8/8 verloren, -$60 in 7 Tagen
- **ETHUSD ist einziger verlässlicher Winner:** 80% WR, +$13.61
- Counter-Drift-Drama: totalTrades oszilliert weiter bidirektional (Datenqualität-Thema)
- Wochenende typisch FLAT, keine Activity erwartet

### Alerts (OBSERVE-MODE: keine Notification)
- DD -22.67% > 20% Auto-Stop-Schwelle (Mechanismus fehlt weiterhin)
- GitHub PAT hardcoded Tag 14+ (KRITISCH)
- Marvin 40+ Tage offline → leise bleiben

### Nächste Aktion
- Nichts (OBSERVE-MODE)
- Nächster HB in ~30min

---
*Auto-log via Marvis Heartbeat Cron*