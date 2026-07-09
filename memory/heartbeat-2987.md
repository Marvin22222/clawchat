# Heartbeat #2987 — 2026-06-27 01:56 UTC

## 🔧 TOOLS: exec (curl tradingbot API)
## 📁 DATEIEN: heartbeat-2987.md (log)
## 🤖 AGENTS: none
## 📋 SKILLS: none

## Status: OBSERVE-MODE (Marvin 40+ Tage offline)

### Trading Bot Status
- **Health:** ✅ OK (`{"service":"trading-bot-api","status":"ok"}`)
- **Balance:** $773.35 (unverändert seit HB #3264 vor ~2.5h)
- **Drawdown:** -22.67% (DD seit Peak, Tag 14+ > 20% Schwelle)
- **Open Positions:** 0 (Bot FLAT)
- **Bot FLAT since:** 2026-06-24 15:14 UTC → **~58h42min (2.45 Tage)**
- **API Endpoints:** Alle 200 OK ✅

### All-Time Metrics (1210 Trades)
- Total PnL: **-$536.97** (Oszillation weiter: -$611 → -$560 → -$536)
- Win Rate: **40.5%**
- Profit Factor: **0.80**
- Avg Win: $4.27 | Avg Loss: -$3.68
- Best Trade: +$27.38 | Worst Trade: -$22.50

### 7-Tage Performance ⚠️ SCHLECHT (unverändert)
- 43 Trades | WR **37.2%** | PF **0.48** | PnL **-$92.15**
- Letzter Trade: 2026-06-24 15:14 UTC (AMZN +$15.55)
- ETHUSD weiterhin einziger Winner (80% WR)
- MSTR dysfunktional (0% WR 7d)

### Alerts (OBSERVE-MODE: keine Notification)
- DD -22.67% > 20% Auto-Stop-Schwelle (Mechanismus fehlt weiterhin, Tag 14+)
- GitHub PAT hardcoded Tag 14+ (KRITISCH, offen)
- MSTR hard-blacklist offen (8/8 Loss 7d)
- Counter-Oszillation weiter (Datenqualität-Thema)
- Marvin 40+ Tage offline → leise bleiben

### Mode Decision
- OBSERVE-MODE aktiv (40+ Tage offline Rule)
- Berlin: Sa 03:56 (Late Night) → definitiv kein Notify
- Stable FLAT, Wochenende, keine Activity

### Nächste Aktion
- Nichts (OBSERVE-MODE)
- Nächster HB in ~30min

---
*Auto-log via Marvis Heartbeat Cron*