# Heartbeat #2993 — 2026-06-18 18:56 UTC (20:56 Berlin Do 18.06)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule)
**Δ-Time:** +56 min seit HB #2992 (18:00 UTC) — Evening-Beat

## API Quick Check (18:56 UTC)
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}` ✅
- `GET /api/open-trades` → **0 open** (FLAT, weiterhin)
- `GET /api/balance` → 200 OK, $866.27
- `GET /api/closed-trades?days=1` → 8 records, -$8.72 (3W/5L, WR 37.5%, PF 0.76)
- `GET /api/overview` → leer (kein Wert, vermutlich P&L=$0 weil FLAT)

## Account Status (18:56 UTC)
- **Balance $866.27** (= #2992, stabil)
- **Equity $866.27** (= Balance, **FLAT — keine offenen Pos**)
- **Streak: WIN length 2** (unverändert)
- **Open Positions: 0** — **Stillstand jetzt ~8h25min** seit AMZN close @ 10:31 UTC

## Closed Trades Today (rolling 24h via /api/closed-trades?days=1)
- 10:31 AMZN +$14.08 ✅
- 08:09 NVDA +$12.67 ✅
- 08:00 TSLA -$3.74 ❌
- 00:04 ETHUSD +$0.88 ✅
- 19:39 AMD -$3.83 ❌ (gestern)
- 19:29 BTCUSD -$4.37 ❌ (gestern)
- 19:25 MSTR -$10.78 ❌ (gestern)
- 18:58 META -$13.63 ❌ (gestern)
- **Net 1d: -$8.72** (3W/5L, WR 37.5%, PF 0.76)

## SSH-Trigger Status (Auto-Stop Eval)
Letzte dokumentierte Eval war HB #2992: **9/11 FIRED, 3 cleared (Margin, DEEP-26, DEEP-27)**
- 🟢 Auto-Stop CONDITION NICHT ERFÜLLT (9/11 < 10/11) — formal sicher
- Equity $866.27 ≤ $980 → CONDITION-Wert 1 von 2 wäre erfüllt, aber SSH nicht 10/11 → Auto-Stop CONDITION nicht erfüllt

## Beobachtungen
1. 🟢 **Bot komplett FLAT seit 8h25min** — kein Marktrisiko, neuer Stillstand-Rekord
2. 🟢 **Balance stabil $866.27** — keine offenen Pos, keine Marktbewegung im P&L
3. 🟢 **Kein neuer Trade seit 10:31 AMZN** — Markt vermutlich ruhig oder Filter aktiv
4. 🟢 **Streak WIN length 2** unverändert
5. 🟢 **API alle reachable** — keine Timeouts heute Abend (war #2989 morgens noch 28s)
6. 🟢 **Standing Rule OBSERVE-MODE bleibt** — kein Notify, kein SSH
7. 🟢 **Auto-Stop CONDITION weiterhin NICHT erfüllt** (9/11 < 10/11)

## Lessons HB #2993
- Bei HB #2992 wurde DEEP-25 RECOVERED +0.45pp dokumentiert → kritische Zone verlassen
- Auto-Stop CONDITION seit #2992 zum ersten Mal seit #2843 NICHT erfüllt
- /api/overview gibt bei FLAT keinen Wert zurück (leere Antwort) — normales Verhalten

## Standing Rule (HB #2993)
- Marvin 40+ Tage offline → KEIN Telegram-Notify
- KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🟢🟢 Auto-Stop CONDITION NICHT ERFÜLLT (9/11 < 10/11)
- 🟢🟢 0 OPEN POS seit 8h25min
- 🟢🟢 MARGIN 100% FREE
- 🟢 DEEP-25/26/27 cleared (3 zones OUT, 8 zones IN)
- 20:56 Berlin — Evening
- ❌ KEIN Telegram-Notify

## Nächste Aktion
**HEARTBEAT_OK** — kein Handlungsbedarf, stable FLAT state
**Next HB:** ~19:26 UTC (21:26 Berlin Do 18.06) — Evening-Beat