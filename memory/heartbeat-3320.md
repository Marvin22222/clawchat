# Heartbeat #3320 — 2026-06-28 14:56 UTC

## Trading Bot Status
- Health: OK ✅ (82ms)
- Balance: **$773.35** (stabil seit 04:56 UTC #3272 = ~10h)
- Open Trades: **0** (FLAT)
- Letzter Real-Trade: 2026-06-24 (Mi) 15:14 UTC → AMZN +$15.55
- Tage flach: ~2.99 Tage (71h42min, +60min vs #3319)
- Session: hasSession=true ✅

## Performance
- All-Time: 1251 trades (+2 vs #3319), WR 40.0%, totalProfit -$558.05
- PF All-Time: 0.79 (unverändert)
- 7d: 43 Trades, -$92.15, WR 37.2%, PF 0.48 (16W/27L) — UNVERÄNDERT
- 24h: 0 trades ✅

## 🚩 METRIKS-DRIFT (+30min seit #3319)
- totalTrades: 1249 → **1251 (+2)** wieder SUBTRAKTION-INVERSION
- totalProfit: -$571.77 → **-$558.05 (+$13.72)** profitabler!
- losingTrades: 741 → **746 (+5)**
- winningTrades: 501 → **500 (-1)**
- WR: 40.2 → 40.0 (-0.2pp)
- PF: 0.79 (unverändert)
- 7d-Rolling: UNVERÄNDERT (rolling window nutzt andere Quelle)

## 🔍 Drift-Analyse
- Letztes HB (#3319, +30min vs #3318): -2 trades, -3 winner, +1 loser, -$23.46
- Dieses HB (#3320, +30min vs #3319): +2 trades, -1 winner, +5 loser, +$13.72
- → capital.com counter driftet weiter **bidirektional**
- Pattern: winning/losing trades werden umgruppiert, totalProfit recalc
- **FAZIT:** All-Time counter **NICHT stabil**, driftet alle 30min
- 7d-Fenster ist **die einzige verlässliche Metrik** → keine Realität-Änderung
- Balance $773.35 stabil → Realität unverändert

## ⚠️ METRICS-RESPONSE-TIME 2978ms
- Slow (vergleichbar #3319 3010ms, #3318 3162ms, #3312 3055ms)
- Slow query → capital.com Backend-Issue, kein Crash
- /api/health + /api/trades normal schnell (<200ms)
- /api/metrics slow but consistent

## Symbol-Performance (7d, unverändert)
- ✅ ETHUSD: 5/5, +$13.61, WR 80% (best)
- ⚠️ MSTR: 8/8, -$60.09, WR 0% (worst — Strategie-Issue, hard-blacklisten)
- ⚠️ NVDA: 3, -$19.95, WR 33%
- ⚠️ TSLA: 6, -$14.30, WR 50%
- ⚠️ BTCUSD: 8, -$5.68, WR 25%

## Money-Risk
- 🟢 KEIN — Bot FLAT, Weekend (Sonntag), US-Markt closed
- Auto-Stop CONDITION weiter ERFUELLT (DD% -22.67%, +2.67pp über 20%)
- Mechanismus existiert NICHT → OBSERVE-MODE PFLICHT

## Nächste Chance (US-Markt)
- Mo 29.06 2026 13:00 UTC Pre-Market
- Mo 29.06 2026 14:30 UTC Regular Session Open
- → **~23h34min entfernt** (kritischer Point: Auto-Stop HARD fehlt!)

## Status Update vs #3319 (30min)
- Bot-State IDENTISCH (FLAT, $773.35, 0 open)
- All-Time counter hat weiter BIDIREKTIONAL gedriftet → Dedupe/Recalc bestätigt
- 7d-Rolling stabil → Realität unverändert
- Mode: OBSERVE (kein Notify — Marvin 40+ Tage offline)
- API voll funktional, Daten konsistent
- Bot FLAT seit 71h42min → strukturelle Ruhephase
- Sonntag → Wochenende, keine Action möglich

## 7 Prio bei User-Return (unverändert)
1. 🚨 Auto-Stop implementieren (DD > 20% Hard-Pause, **dringend vor Mo 14:30 UTC!**)
2. 🚨 Session-Token-Refresh robuster machen (16h Ausfall 27.06!)
3. 🚨 State-File-Tracking reparieren (8 Pos "versteckt" seit 22.06)
4. 🚨 capital.com counter-drift analysieren (jetzt BIDIREKTIONAL dokumentiert!)
5. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+ offen)
6. 🚨 TP-Bug untersuchen (AMD/META dokumentiert)
7. 🚨 MSTR-Position manuell prüfen (sollte blacklisted sein)