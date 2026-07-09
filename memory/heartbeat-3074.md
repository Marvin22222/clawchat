# HB #3074 — 2026-06-21 17:26 UTC (So, 19:26 Berlin)

## API-Check (Trading Bot)
- /api/health: ✅ ok
- /api/balance: $866.27 (flat)
- /api/trades: 0 open
- /api/metrics (capital.com source):
  - All-time: 1246 trades (vs 1242 #3073, +4), WR 39.3% (489+1W/750+3L), PF 0.75, totalPnl -$656.38 (vs -$671.49 #3073, +$15.11 reconciliation drift)
- /api/closed-trades?days=7:
  - 63 trades, 23W/40L, WR 36.5%, PF 0.48, totalPnl -$118.26
  - Last trade: 2026-06-18T10:31:23Z (AMZN +$14.08, NVDA +$12.67, TSLA -$3.74, ETHUSD +$0.88, AMD -$3.83)

## Beobachtung
- FLAT-Dauer: ~103h (von 18.06 10:31 → 21.06 17:26 = 4 Tage 6h 55min)
- Rekord-FLAT hält weiter
- All-time PnL drift via capital.com reconciliation: +$15.11 seit #3073 (06.06. API-Refresh Architecture-Change → capital.com wird nicht mehr von balance-calculator gepusht, nur noch beim Pull aus DB)
- SSH-Trigger-Status: 10/11 FIRED, Auto-Stop CONDITION ERFUELLT (Equity $866.27 ≤ $980), aber Mechanismus existiert nicht → OBSERVE-MODE
- Marvin 40+ Tage offline → KEIN Notify
- 🚨 Security Incident GH PAT hardcoded bleibt offen (Token-Rotation Marvin's Call)

## Aktion
- SESSION-STATE.md aktualisiert
- heartbeat-state.json aktualisiert
- Keine externen Notifications (OBSERVE-MODE)
- Sonntag-Abend, nichts Neues → still bleiben
