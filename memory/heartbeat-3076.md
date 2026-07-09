# HB #3076 — 2026-06-21 18:56 UTC (So, 20:56 Berlin)

## API-Check (Trading Bot)
- /api/health: ✅ ok
- /api/balance: $866.27 (flat)
- /api/trades: 0 open
- /api/metrics (capital.com source):
  - All-time: 1246 trades (vs #3075 1246 = gleich), WR 39.4% (491W/749L, sum=1240 ≠ 1246 → 6-trade reconciliation gap), PF 0.75, totalPnl **-$655.75** (vs #3075 -$658.88, **+$3.13 reconciliation drift UP**)
- /api/closed-trades?days=7: 63 trades, 23W/40L, WR 36.5%, PF 0.48, totalPnl -$118.26 (unverändert)
- Last trade: 2026-06-18T10:31:23Z (AMZN +$14.08)

## Beobachtung
- FLAT-Dauer: ~80h 25min (von 18.06 10:31 → 21.06 18:56 = 3 Tage 8h 25min)
- **Rekord-FLAT hält weiter** — 4. Tag in Folge, 0 neue Trades Sonntag
- All-time reconciliation drift diesmal **positiv** (+$3.13) — capital.com zieht den totalProfit leicht hoch, Summe 1240 ≠ totalTrades 1246 (capital.com inkludiert 6 Deals nicht in unserer DB)
- SSH-Trigger-Status: 10/11 FIRED, Auto-Stop CONDITION ERFUELLT (Equity $866.27 ≤ $980), Mechanismus existiert nicht → OBSERVE-MODE
- Marvin 40+ Tage offline → KEIN Notify
- 🚨 Security Incident GH PAT hardcoded bleibt offen (Token-Rotation Marvin's Call)

## Aktion
- SESSION-STATE.md aktualisiert (#3075 → #3076)
- heartbeat-state.json aktualisiert
- Keine externen Notifications (OBSERVE-MODE)
- Sonntag-Abend, nichts Neues → still bleiben
