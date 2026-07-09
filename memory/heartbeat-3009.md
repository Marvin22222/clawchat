# Heartbeat #3009 — 2026-06-19 05:56 UTC

**Time:** 05:56 UTC = 07:56 CEST (Berlin)
**Type:** Pre-Morning Heartbeat (4 min vor QUIET WINDOW-Ende 08:00)
**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule: kein Telegram-Notify)

## Trading-Bot Status

| Metrik | Wert | Δ zu #3008 |
|---|---|---|
| API Health | ✅ ok | stabil |
| Open Positions | 0 | stabil |
| Balance | $866.27 | stabil |
| Equity | $866.27 | stabil |
| HWM | $1,146.00 | -0.34 DOWN-Shift stabil |
| DD% | -24.41% | stabil |
| Max DD | -26.49% @ 17.06. | stabil |
| Flat-Dauer | ~19h25min | +30min (NEUER REKORD) |

## Performance-Snapshot

- **Today:** 3 trades 2W/1L +$23.01 (RECONCILED, WR 66.7%, PF 7.15)
- **7d Rolling:** 91 trades 31W/60L -$144.11 (WR 34.1%, PF 0.50)
- **All-Time:** 1311 trades 513W/792L -$641.48 (WR 39.1%, PF 0.77)

## Auto-Stop Monitor

- **SSH-Trigger:** 9/11 (stabil seit #2992, 8+ HB-Zyklen)
- **Condition:** NICHT ERFÜLLT (9 < 10)
- **DEEP-25:** OUT +0.59pp wachsend
- **DEEP-26:** OUT +1.59pp wachsend
- **DEEP-27:** OUT +2.59pp wachsend

## Risiko-Metriken (stabil)

- Sharpe: -4.92
- Sortino: -5.33
- Calmar: -3.42

## Status & Decision

**STABLE_FLAT_AUTO_STOP_CONDITION_NICHT_ERFULLT**

- Keine neue Aktivität seit #3008
- Balance identisch ($866.27)
- HWM-Konvergenz stabil Richtung $1,145-$1,148
- QUIET WINDOW endet 08:00 Berlin (4 min)

## Action

- ❌ KEIN Telegram-Notify (OBSERVE-MODE, Marvin offline 40+ Tage)
- ✅ Heartbeat-State aktualisiert
- ✅ HB-Log geschrieben
- ⏭️  Nächster HB in ~30 min (#3010)