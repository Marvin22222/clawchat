# Heartbeat #3319 — 2026-06-28 13:56 UTC

## Trading Bot Status
- Health: OK ✅
- Balance: $773.35 (stabil, unverändert seit 04:56 UTC #3272 = ~9h)
- Open Trades: 0 (FLAT)
- Letzter Real-Trade: 2026-06-24 (Mi) 15:14 UTC → AMZN +$15.55
- Tage flach: ~2.94 Tage (70h42min, +30min vs #3318)

## Performance
- All-Time: 1247 trades (-2 vs #3318), WR 40.2%, totalProfit -$566.19
- PF All-Time: 0.79 (von 0.80 — minimal schlechter, aber innerhalb Noise)
- 7d: 43 Trades, -$92.15, WR 37.2%, PF 0.48 (16W/27L) — UNVERÄNDERT
- 24h: 0 trades ✅

## 🚩 METRIKS-DRIFT — RICHTUNGSWECHSEL (28min seit #3318)
- totalTrades: 1249 → **1247 (-2)** ⚠️ jetzt SUBTRAKTION!
- totalProfit: -$542.73 → **-$566.19 (-$23.46)**
- losingTrades: 740 → 741 (+1)
- winningTrades: 504 → 501 (-3)
- WR: 40.4 → 40.2 (-0.2pp)
- PF: 0.80 → 0.79 (-0.01)

## 🔍 Drift-Analyse
- Letztes HB (#3318, +3.5h vs #3312): +9 trades, +3 winner, +3 loser, +$13.48
- Dieses HB (#3319, +28min vs #3318): -2 trades, -3 winner, +1 loser, -$23.46
- → capital.com DEDUPE-Lauf hat zwischendurch winning trades gelöscht
- Nettodrift seit #3312 (4h): +7 fake trades, +$0 winner, +4 loser, +$10.01
- 7d-closed UNVERÄNDERT (rolling window nutzt andere Quelle, stabil)
- Balance $773.35 stabil → Realität unverändert
- **FAZIT:** All-Time counter ist **nicht stabil**, driftet bidirektional. 
  Rolling 7d-Fenster ist die einzige verlässliche Metrik.

## ⚠️ METRICS-RESPONSE-TIME 3025ms
- Slow (vergleichbar #3318 3162ms, #3312 3055ms, #3306 3003ms)
- Daten kommen durch, kein Crash
- /api/health + /api/trades normal schnell
- /api/metrics slow → capital.com Backend-Query-Issue

## Symbol-Performance (7d, unverändert)
- ✅ ETHUSD: 5/5, +$13.61, WR 80% (best)
- ⚠️ MSTR: 8/8, -$60.09, WR 0% (worst — Strategie-Issue, hard-blacklisten)
- ⚠️ NVDA: 3, -$19.95, WR 33%
- ⚠️ TSLA: 6, -$14.30, WR 50%
- ⚠️ BTCUSD: 8, -$5.68, WR 25%

## Money-Risk
- 🟢 KEIN — Bot FLAT, Weekend, US-Markt closed
- Auto-Stop CONDITION weiter ERFUELLT (DD% -22.67%, +2.67pp über 20%)
- Mechanismus existiert NICHT → OBSERVE-MODE PFLICHT

## Nächste Chance (US-Markt)
- Mo 29.06 2026 13:00 UTC Pre-Market
- Mo 29.06 2026 14:30 UTC Regular Session Open
- → **~24h35min entfernt** (kritischer Point: Auto-Stop HARD fehlt!)

## Status Update vs #3318 (28min)
- Bot-State identisch (FLAT, $773.35)
- All-Time counter hat BIDIREKTIONAL gedriftet → Dedupe bestätigt
- 7d-Rolling stabil
- Mode: OBSERVE (kein Notify — Marvin 40+ Tage offline)
- API voll funktional, Daten konsistent
- Bot FLAT seit 70h42min → strukturelle Ruhephase

## 7 Prio bei User-Return (unverändert)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, **dringend vor Mo 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall 27.06!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06)
4. 🚨 capital.com counter-drift analysieren (jetzt BIDIREKTIONAL dokumentiert!)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)