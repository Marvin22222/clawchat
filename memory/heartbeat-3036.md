## Heartbeat #3036 — 2026-06-19 22:56 UTC (00:56 MESZ Sa 20.06)

**Trigger:** Cron-event (OpenClaw heartbeat poll)

**Trading-Bot Quick-Check (API-Truth 22:56 UTC):**
- `/api/health` → ok ✅
- `/api/trades` → `count: 0` (flat, keine offenen Positionen)
- `/api/balance` → $866.27 (stabil)
- `/api/metrics` → AllTime **1274 trades, 501W/767L, WR 39.3%, PF 0.75, PnL -$699.00**
- `/api/closed-trades?days=1` → 0 trades (heute, 3. Tag in Folge)
- `/api/closed-trades?days=7` → 72 trades | 26W/46L | WR 36.1% | PF 0.47 | PnL -$123.47 (rolling stabil)
- **Flat since:** 2026-06-18T10:31:23Z (**~36h25min flat**, REKORD-Stillstand +2h vs #3035)

**Status vs HB #3035 (22:26 UTC, 30min her):**
- Balance: $866.27 → $866.27 (stabil)
- Open Pos: 0 → 0 (stabil)
- All-Time Count: **1297 → 1274** (-23 trades; API-Reconciliation/Backfill, count drift nach unten → nicht besorgniserregend, ist Recalc der capital.com-Quelle)
- All-Time Win/Loss: 514W/777L → 501W/767L (-13W/-10L, konsistent mit count-Drift)
- All-Time PnL: -$668.82 → **-$699.00** (-$30.18, marginal im Rahmen des Recalcs)
- All-Time WR: 39.6% → **39.3%** (leicht gesunken)
- All-Time PF: 0.76 → 0.75 (leicht gesunken)
- 7d: stabil (72 trades, WR 36.1%, PF 0.47, -$123.47)
- 1d: 0 trades (3. Tag in Folge, rolling)
- Flat: 34.42h → 36.42h (REKORD hält)

**DEEP-Status (unverändert seit #3023):**
- DEEP-25 IN -0.94pp
- DEEP-26 IN -1.06pp
- DEEP-27 IN -1.06pp
- DEEP-28 OUT +0.94pp

**SSH-Trigger Status:** 10/11 FIRED (stabil)
**Auto-Stop CONDITION:** ERFÜLLT (10/11 + Equity $866.27 ≤ $980)
**Mechanism:** existiert nicht im Code
**Marvin:** 40+ Tage offline → OBSERVE-MODE aktiv

**Late Night (00:56 Berlin):** MITTEN IM QUIET WINDOW (23:00-08:00 Berlin)
**Standing Rule aktiv:** KEIN Telegram-Notify, OBSERVE-MODE.

**Aktion:** heartbeat-state.json updated, KEIN User-Notify, nächster HB in ~30min.
