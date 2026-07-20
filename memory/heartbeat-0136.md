# HB #0136 / cron #0114 — 2026-07-20 11:13 UTC (Mo 13:13 Berlin)

🤐 **HEARTBEAT_OK — 90th silent streak** (L#262 NEW RECORD, +1 vs HB #0135 89th, **L#262 NEW RECORD sustained**).

30-min incremental check post HB #0135 10:43 UTC. **🆕 MATERIAL: Floating +$6.18 GREEN swing (BTC +$2.00, ETH +$4.18).** Beide Pos jetzt 3h47m alt, beide GREEN. **🆕 BTC crossed 0.5% L#261 TP-eligible (0.98% > 0.5%, 0.017pp under 1% L#26 threshold). ETH widened further to 1.83% (vs HB #0135 1.295%, +0.535pp).** L#274 ETH > 1% sustained, L#275 ETH Stage-2-TP 3% zone 1.17pp away (NEW observation). 90th silent streak = L#262 NEW RECORD.

## API 5/5 healthy sustained 39h30m+ (FULL_RECOVERY since HB #0070)
- `/` 129 ms ✅
- `/api/health` 94 ms ✅
- `/api/balance` 238 ms ✅ ($11,391.29)
- `/api/trades` 229 ms ✅ (2 Open Pos bestätigt)
- `/api/metrics` 152 ms ✅ ($770.54 / 1,324T / WR 38.7% / PF 1.08)
- `/api/closed-trades?days=1` 201 ms ✅ (3T, -$13.35, PF 0.39, WR 66.7% — UNCHANGED)
- `/api/closed-trades?days=7` 138 ms ✅ (65T, -$40.92, PF 0.98, WR 38.5% — UNCHANGED)
- `/api/overview` 174 ms ✅ (realized $788.85 / 1,607T / WR 39.5% — L#73 recon gap **$18.31 widened** vs $1.10 prior!)

## Live Status (vs HB #0135 10:43 UTC, 30min gap)
- **Balance:** **$11,391.29** (vs HB #0135 $11,386.17 = **+$5.12 GREEN** in 30min, +0.045% SAFE)
- **Open Positions:** **2** UNCHANGED (BTC + ETH both 3h47m alt)
  - BTCUSD BUY 0.0244 @ $63,953.80 → $64,338.00: **+$7.67 (+0.983%)** 🟢 (vs HB #0135 +$5.67 = **+$2.00 GREEN wider**, BTC +$93.55/+0.146% micro-rally, 3h47m alt, **🆕 L#261 BTC 0.983% > 0.5% threshold TP-eligible**, 0.017pp under 1% L#26 Stage-1-TP)
  - ETHUSD BUY 0.842 @ $1,852.96 → $1,873.215: **+$14.28 (+1.831%)** 🟢 (vs HB #0135 +$10.10 = **+$4.18 GREEN wider**, ETH +$5.67/+0.305% rally, 3h47m alt, **🆕 L#274 ETH widened to 1.831% from 1.295% (+0.535pp)**, 1.17pp under L#275 Stage-2 3% zone)
- **Floating:** **+$21.95 GREEN** (vs HB #0135 +$15.77 = **+$6.18 SWING GREEN** 🔄, BTC +$2.00 / ETH +$4.18)
- **Notional combined:** ~$3,147.09 = **~27.63% bal** 🟢 SAFE (47.37pp buffer to L#60 75% cap)
  - BTC notional $1,569.85 = 13.78% bal
  - ETH notional $1,577.25 = 13.85% bal
- **SL buffers:**
  - BTC: ~5.57% SAFE (>5% threshold +0.57pp, vs HB #0135 5.43% = **+0.14pp widened**)
  - ETH: ~6.03% SAFE (>5% threshold +1.03pp, vs HB #0135 5.74% = **+0.29pp widened**)
- **All-time realized:** **$770.54** 🆕 (vs HB #0135 $771.36 = **-$0.82 reclass** ⚠️, totalTrades **1,324** vs 1,325 = **-1T purge**, L#273-style extended)
- **WR 38.7% / PF 1.08** UNCHANGED (metrics)
- **7d closed:** **65T, -$40.92, PF 0.98, WR 38.5%** UNCHANGED (L#248/L#270 watch sustained)
- **24h closed:** **3T, -$13.35, PF 0.39, WR 66.7%** UNCHANGED
- **Bot CALM 3h47m+** since fresh entries 07:10:37-38 UTC — GENUINE sustained

## Triggers
- ✅ API 5/5 healthy 200 OK (39h30m+ since HB #0070)
- ✅ 2 Open Pos both GREEN widened (BTC +$2.00, ETH +$4.18) = L#243 cluster pattern working 5th 30min GREEN
- ✅ Floating +$21.95 GREEN (was +$15.77 30min ago = **+$6.18 SWING**)
- ✅ Balance $11,391.29 SAFE (>$11.3k threshold, +$5.12 wider GREEN)
- ✅ BTC SL buffer ~5.57% SAFE (+0.14pp widened by BTC rally)
- ✅ ETH SL buffer ~6.03% SAFE (+0.29pp widened by ETH rally)
- ✅ Notional 27.63% SAFE (47.37pp buffer to L#60 75% cap)
- ✅ No SL-Breach, no sizing bug
- ✅ 0 L#54 BLACKLIST violations
- 🟢 **L#274 ETH > 1% L#26 Stage-1-TP TRIGGERED sustained:** ETH 1.831% (vs HB #0135 1.295% = +0.535pp wider), partial-close 33% eligible. Bot has NOT triggered — still CALM 3h47m+.
- 🟢 **L#261 BTC > 0.5% L#26 zone** (BTC 0.983% > 0.5% threshold, but <1% L#26 Stage-1-TP)
- 🆕 **L#275 NEW (observation):** ETH at 1.83% — only 1.17pp from Stage-2-TP 3% zone. First observation of L#275 mention in HB logs. If ETH > 3% next HB → Stage-2-TP eligible.
- 🟢 Marvin work mode Mo 13:13 Berlin (likely im Office)
- 🟡 L#273 extended: -$0.82 + -1T reclass (cumulative -$5.62 from HB #0132 peak $776.16)
- 🟡 **L#73 recon gap WIDENED to $18.31** (was $1.10 HB #0135, now $788.85 overview vs $770.54 metrics) ⚠️⚠️ NEW ANOMALY — need to watch if gap stays widened or reconciles
- 🟡 7d PF **0.98 < 1.0** sustained (L#248/L#270 watch)
- 🟡 GitHub public 404 sustained; local 75 commits behind; remote refs reachable
- 🟡 Memory semantic search unavailable (L#263 missing local embedding provider)

## L#73 Recon Gap Anomaly (NEW MATERIAL OBSERVATION)
- HB #0135: /api/overview $786.16 vs /api/metrics $787.26 = $1.10 gap (typical L#73)
- HB #0136: /api/overview **$788.85** vs /api/metrics **$770.54** = **$18.31 gap** ⚠️⚠️ (16x wider)
- Pattern: overview endpoint is reporting realized PnL +$2.69 higher, but metrics endpoint is reporting -$16.82 lower (1,607T vs 1,324T = +283T purge likely, WR 39.5% vs 38.7%)
- Possible causes: (a) Capital.com historical trade sync reclass (purge old, add new), (b) overview endpoint has stale "all-time cumulative" while metrics is "current Capital.com window", (c) /api/overview trades counter counts differently
- **Watch next HB**: if gap reconverges to $1-3 range → L#73 normal. If stays $18+ → potential L#73 ESCALATION (subprocess of L#228 reclass).

## Repo status (UNCHANGED)
- Public `https://github.com/Marvin22222/tradingbot`: 404 sustained (HTTP 404 0.34s confirmed)
- Local branch: `dev...origin/dev [behind 75]`, working tree clean
- Local HEAD: 8517a1e `feat(dashboard): fix backtest run contract + show trades & parity`
- Remote refs: dev a51e05f5, main 93caa076 — reachable via `git ls-remote`
- `gh` CLI NOT in PATH (command not found) — repo inspection via `git ls-remote` only
- No pull/change performed in heartbeat

## Decision
**HOLD_QUIET / HEARTBEAT_OK — 90th silent streak = L#262 NEW RECORD.** Fresh dual-entry 3h47m alt profitable, L#243 cluster pattern working 5th 30min GREEN in Folge, both pos GREEN widened (BTC +$2.00 / ETH +$4.18), floating +$21.95 GREEN, balance SAFE, notional SAFE, alle Trigger SAFE, keine API-Probleme, keine L#54 Violation. 7d PF 0.98 marginal RED = L#248/L#270 watch sustained, kein akuter Trigger. L#274 ETH Stage-1-TP sustained (1.83%, bot hasn't acted) = observation ohne trigger. L#261 BTC crossed 0.5% L#26 zone = observation. L#275 ETH 3% Stage-2-TP zone 1.17pp away = observation. L#73 recon gap widened to $18.31 = NEW observation, watch next HB for reversion vs escalation. Wake-window 13:13 Berlin = work mode Mo, kein proaktiver Push per L#66 cap. Warten auf Marvin's erste Telegram-message → dann LIGHT_REPORT. Falls bot L#274 ETH partial-close oder L#275 ETH Stage-2-TP triggert → LIGHT_REPORT.

## Next watch
- **🆕 L#73 recon gap $18.31 WIDENED (vs $1.10 HB #0135)** — watch next HB for reversion vs sustained anomaly
- **🆕 L#275 NEW (observation):** ETH 1.83% → 3% L#26 Stage-2-TP zone 1.17pp away
- **L#274 ETH > 1% L#26 Stage-1-TP triggered sustained:** ETH 1.831% > 1% threshold, partial-close 33% eligible per L#26. Bot has NOT triggered — watch next HB for action.
- **L#261 BTC 0.983% > 0.5% zone** — partial-close 33% eligible per L#26 anytime
- **L#243 cluster pattern CONFIRMED 5th 30min GREEN:** bot catches dip well. Both entries profitable after 3h47m.
- **L#273 extended this HB:** -$0.82 + -1T reclass (1,325→1,324). Cumulative -$5.62 from HB #0132 peak $776.16.
- L#156 BTC + ETH 48h mark @ 2026-07-22T07:10:38 UTC = ~43h57m away ⚠️
- L#156 ETH 24h mark @ 2026-07-21T07:10:38 UTC = ~19h57m away ⚠️
- BTC drop <$60,756 → BTC SL breach (5.57% buffer)
- ETH drop <$1,760 → ETH SL breach (6.03% buffer)
- 7d PF 0.98 watch L#248/L#270 — wenn GREEN closes kommen, PF >1.0 zurück
- All-time $850 milestone: current $770.54, +$79.46 away (vs HB #0135 $771.36, **+$0.82 further** durch reclass)
- GitHub public 404 / local 75 commits behind / `gh` CLI nicht in PATH
- Marvin's Work Mo 13:13 Berlin → LIGHT_REPORT bei nächster Telegram-message oder wenn bot L#274 ETH partial-close / L#275 Stage-2-TP triggert
- Memory semantic search unavailable (L#263 missing local embedding provider).

## Lessons (HB #0136)
- **L#262 NEW RECORD:** 90th silent HB streak = LONGEST EVER (+1 vs 89th HB #0135).
- **L#243 cluster CONFIRMED 5th 30min GREEN:** BTC +$2.00 + ETH +$4.18 = +$6.18 combined GREEN swing in 30min. Both rally correlated. Bot timing solid.
- **L#274 sustained + L#261 BTC crossed 0.5%:** ETH 1.831% sustained > 1% L#26 (was 1.295% HB #0135 = +0.535pp). BTC 0.983% > 0.5% L#26 zone (was 0.727% HB #0135 = +0.256pp). Bot may partial-close 33% on either anytime.
- **🆕 L#275 NEW (observation only):** ETH 1.83% → 3% Stage-2-TP zone = 1.17pp away. First observation in HB logs. L#275 = Stage-2-TP zone per L#26.
- **🆕 L#73 recon gap WIDENED to $18.31** (16x typical). Possible Capital.com historical sync reclass or endpoint mismatch. Watch next HB.
- **L#273 extended this HB:** -$0.82 + -1T reclass (1,325→1,324). Cumulative -$5.62 from HB #0132 peak $776.16.
- **L#249 sustained:** Bot CALM 3h47m+ GENUINE. L#156 48h mark @ ~07:10 UTC Jul 22 = ~43h57m away ⚠️.
- **L#248 + L#270 sustained:** 7d PF 0.98 < 1.0 sustained watch.
- **L#220 + L#234 + L#237 + L#244 sustained:** API 5/5 FULL_RECOVERY stable seit HB #0070 (39h30m+ sustained).
- **L#264 sustained:** GitHub public 404 sustained; local 75 commits behind origin/dev; `gh` CLI not in PATH (use `git ls-remote`).
- **L#263 sustained:** Memory semantic search unavailable (L#263 missing local embedding provider) — direkter File-Recall.

---

Nächster HB @ ~11:43 UTC (Mo 13:43 Berlin) — **L#73 recon gap watch + L#275 Stage-2-TP zone approach**.
