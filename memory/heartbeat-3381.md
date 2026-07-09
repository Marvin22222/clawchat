# HB #3381 — 30.06.2026 15:06 UTC / 17:06 CEST Berlin Di

## Status
- **API:** UP-200-DEGRADED
  - /health 200 in 2.3s ✅
  - /trades 200 in **13.8s** ⚠️ (degraded, war 95ms in #3380)
  - /balance TIMEOUT 10s ❌
  - /metrics TIMEOUT 10s ❌
  - /closed-trades TIMEOUT 10s ❌
- **Bot:** Operational, 7 Open Positions (war 8 in #3380)
- **Down-Since:** 29.06.2026 15:35 UTC (Backend-Recovery 12:30 UTC, also seit 2h36min UP)

## Veränderungen seit #3380 (14:36 UTC, 30min)

### 🔥 TSLA CLOSED (likely WIN!)
- TSLA BUY war +$254.56 (+9.19%) bei 14:36, **nun nicht mehr in open positions**
- Notional $14,139 (35% aller Pos) → komplett weg
- Vermutung: capital.com server-side TP/SL hat gefeuert ODER Bot hat manuell geschlossen
- /api/closed-trades TIMEOUT → kann Close-Details nicht bestätigen (Preis, Zeit, finaler PnL)

### Leverage-Reduktion
- 4.01x → **2.60x** (-35%)
- Total Notional: $40,385 → $26,166
- **Großes De-Risking** — Puffer zum 5x-Threshold jetzt 2.4x (war 1x)

### MSTR Direction Reversal
- BUY +$34.33 (14:36) → **SELL -$2.54** (15:06)
- MSTR-SELL Entry @ 83.77 um 14:55, Größe 41.53 Stück = $3,479
- Hat BUY um 14:02 mit -$35.22 Close geschlossen, dann 53min später SELL eröffnet
- Bot reversiert aggressiv — neuer Pattern

### AMZN Deepening
- -$9.86 → **-$55.22** in 30min (entry 241.09 → 238.015 = -1.27%)
- Worst Position jetzt AMZN (vorher NVDA)
- Größe 20.1 Stück = $4,784 notional
- Trigger für User-Notify wenn unter -$100

### Top Performers
- AMD BUY +$90.08 (+8.85%) — entry 552.62, now 564.045
- META SELL +$81.27 (+7.07%) — entry 561.95, now 552.72
- 4 Winners, 3 Losers unter den 7 Pos

## Telegram-Trigger Check
- ❌ Hebel >5x → 2.60x (OK)
- ❌ TSLA -$100+ → TSLA closed (likely win)
- ❌ Daily PnL <-$400 → /api/metrics timeout, aber floating +$92 + TSLA close macht wahrscheinlich NET positiv
- ❌ Balance-Anomalie-Alert → keine Eskalation ohne User-Return

**→ SILENT ACK, kein Telegram-Spam (Lesson #2)**

## Watchlist HB #3382 (15:36 UTC)
1. **API-Recovery prüfen** — wenn /balance/metrics/closed-trades wieder normal → war transient (vermutlich capital.com API-Lag)
2. **TSLA Close-Details** — wenn /closed-trades recovered: Close-Preis + finalen PnL loggen
3. **AMZN Trajectory** — wenn weiter fallend Richtung -$100 → ggf. Telegram
4. **Daily PnL Update** — wenn /metrics recovered: war -$260 bei #3379, sollte mit TSLA-Close jetzt deutlich besser sein
5. **MSTR SELL Tracking** — neuer Pattern, beobachten ob wieder 4min-Trade wie bei BUY

## User-Return vermutlich 17-19 CEST
- Balance-Anomalie $10,071 vs $753 → Prio-1 Frage
- TSLA Close-PnL berichten
- API-Degradation Report
- Daily PnL Update

## Lessons (update für 30.06)
- capital.com server-side TP/SL: schon 2x bestätigt (BTCUSD in #3377, jetzt TSLA vermutlich)
- Implizite Safety funktioniert auch bei API-Degradation
- TSLA +$254 in 9min nach Entry 14:35→14:36 = sehr schneller Move (+9.19%)
- MSTR Direction-Flip in 53min: BUY-Close → SELL-Open → typisches Bot-Verhalten bei Signal-Change
- Hebel-Drop nach Big-Close = natürliches De-Risking ohne manuelles Eingreifen

---

*Snapshot 30.06.2026 15:06:00 UTC | Backend UP 2h36min | 7 Pos, 4W/3L, lev 2.60x | Silent-Mode aktiv | Next: HB #3382 in 30min*
