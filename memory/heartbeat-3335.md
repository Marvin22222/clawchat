# Heartbeat #3335 — 2026-06-29 00:56 UTC (02:56 Berlin)

## Trading Bot Status
- **Service:** ✅ ok (capital.com session aktiv)
- **Balance:** $770.22 (capital.com live; +$1.09 vs HB#3334 $769.13)
- **DD from $1000 start:** -22.98%
- **Open Positions:** 2 (BTC +0.51%, ETH +0.54%)
  - BTCUSD BUY @ $59,310.75, size 0.0018 → aktuell $59,505.10, +$0.27
  - ETHUSD BUY @ $1,564.26, size 0.074 → aktuell $1,569.93, +$0.31
- **Floating PnL kombiniert:** +$0.58
- **Closed Today:** 2 trades, beide verloren (-$3.70: BTC -$2.07, ETH -$1.63) — beide 22:53 UTC
- **All-Time Metrics:** 1240 trades, WR 39.2%, PF 0.77, totalProfit -$623.66
- **7d:** weiterhin ca. 45 trades, PF ~0.46, -$95.85

## State-Change seit HB#3334
- Open-PnL: -$0.53 → **+$0.58** (Recovery $1.11 über 30min)
- Type: `OPEN-PNL-FLIP-RECOVERY` (minor flip back to green)
- flatHoursBroken: 80.0h (continues, positions offen)
- Keine neue closed trade (last close 22:53 UTC gestern)

## Markt
- BTC ~$59,505 (+0.51% vs entry)
- ETH ~$1,570 (+0.54% vs entry)
- Crypto 24/7 — Sonntag tiefe Nacht, Volatilität minimal
- US-Markt-Open: Mo 14:30 UTC = 13.56h entfernt

## Money-Risk: 🟢 MINIMAL
- Beide Positionen sehr klein (~$107 BTC notional, ~$116 ETH notional)
- Combined floating nur +$0.58, max SL loss ~$53 total
- Sonntag tiefste Nacht Berlin, Markt-Bewegung <1%

## Decision
**OBSERVE-MODE bleibt.** Kein Notify.
- Marvin 40+ Tage offline → kein Notify-Subscriber aktiv
- Money-Risk MINIMAL ($0.58 floating green)
- Sonntag 02:56 Berlin (deepest night)
- State-Change ist Mini-Recovery, kein neuer close
- Auto-Stop HARD weiterhin fehlend (Prio-1 bei User-Return)

## Notizen
- Bot handelt konsistent kleine Sizes seit gestern Abend
- BTC/ETH beide LONG, leichte Erholung vom Eintrittspreis
- Total DD -22.98% relativ stabil zum Vortag
- 1240 trades all-time — steady-state Beobachtung

→ HEARTBEAT_OK (kein user-facing reply, OBSERVE-MODE)