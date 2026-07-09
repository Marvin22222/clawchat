# Heartbeat #3005 — 2026-06-19 03:56 UTC (05:56 CEST Fr)

**Mode:** OBSERVE-MODE (Marvin 40+ Tage offline, Standing Rule)
**Δ-Time:** +2h seit HB #3002 (01:56 UTC) — Night-Beat

## API Quick Check (03:56 UTC)
- `GET /api/health` → `{"service":"trading-bot-api","status":"ok"}` ✅
- `GET /api/trades` → **0 open** (FLAT, weiterhin, Stillstand jetzt ~17h25min seit AMZN close @ 10:31 UTC 18.06)
- `GET /api/risk/summary` → Balance $866.27, Equity $866.27, HWM $1,146.00, DD% -24.41%, Max DD -26.49% @ 17.06
- `GET /api/closed-trades?days=1` → 3 trades 2W/1L +$23.01 (AMZN+NVDA Wins, TSLA Loss) — RECONCILED, UNVERÄNDERT seit #3002

## Account Status (03:56 UTC)
- **Balance $866.27** (= #3002, stabil, 27. HB in Folge UNTER $1k)
- **Equity $866.27** (= Balance, FLAT)
- **HWM $1,146.00** (vs $1,146.34 #3002, **-$0.34 DOWN-Shift marginal**, Recalc-Oszillation setzt sich fort)
- **DD% current: -24.41%** (vs -24.43% #3002, **+0.02pp BESSER marginal**)
- **Max DD: -26.49% @ 2026-06-17** (vs -26.52% #3002, -0.03pp marginal BESSER via HWM DOWN-Shift)
- **Open Positions: 0** — **Stillstand jetzt ~17h25min** seit AMZN close @ 10:31 UTC 18.06 (REKORD!)
- **Free Margin: 100%** (marginUtilizationPct 0%)
- **Streak: 2 WIN** (UNVERÄNDERT, kein neuer Close seit 10:31 AMZN)
- **30d Sharpe -4.92** (vs -4.95 #3002 implied, +0.03 marginal BESSER)
- **30d Sortino -5.33** (vs -5.34 #3002 implied, +0.01 marginal BESSER)
- **30d Calmar -3.42** (= #3002, stabil)

## SSH-Trigger Status: 9/11 FIRED (stabil seit #2992, 7+ HB-Zyklen in Folge)

| # | Trigger | Schwellwert | Aktuell | Status |
|---|---------|-------------|---------|--------|
| 1 | Margin ≥ 50% | ≥ 50% | 0% | 🟢 CLEARED (100% Free Margin) |
| 2 | Equity ≤ $985 | ≤ $985 | $866.27 | 🔴 FIRED (Puffer -$118.73) |
| 3 | Equity ≤ $980 | ≤ $980 | $866.27 | 🔴 FIRED (Puffer -$113.73) |
| 4-10 | DD% ≤ -18% bis -24% | -24% Floor | -24.41% | 🔴 DEEP-18 bis DEEP-24 alle IN |
| 11 | DD% ≤ -25% | -25% Floor | -24.41% | 🟢 CLEARED (Puffer +0.59pp ÜBER) |
| 12 | DD% ≤ -26% | -26% Floor | -24.41% | 🟢 CLEARED (Puffer +1.59pp ÜBER) |
| 13 | Balance ≤ $1000 | ≤ $1000 | $866.27 | 🔴 FIRED (Puffer -$133.73) |

**SSH-Trigger 9/11 FIRED — Margin + DEEP-25/26 alle cleared (3 cleared total).**

## Auto-Stop CONDITION EVALUATION — NICHT ERFÜLLT (stabil seit #2992)

- SSH-Trigger: 9/11 < 10/11 → CONDITION NICHT ERFÜLLT ❌
- Equity $866.27 ≤ $980 → CONDITION ERFÜLLT ✅
- **BEIDE erforderlich → CONDITION NICHT ERFÜLLT** 🟢🟢
- **Bot autonom sicher** (kein Mechanismus sowieso, jetzt formal auch CONDITION nicht erfüllt)

## DEEP-25/26/27 Status (API-Truth)
- DEEP-25 OUT +0.59pp (DD% -24.41 vs -25% Floor, Puffer wächst)
- DEEP-26 OUT +1.59pp (DD% -24.41 vs -26% Floor)
- DEEP-27 OUT +2.59pp (DD% -24.41 vs -27% Floor) — alle OUT wachsend

## 1d Closed (API-Truth /api/closed-trades?days=1)
- **3 trades, 2W/1L, +$23.01, WR 66.7%, PF 7.15** (UNVERÄNDERT seit #3002)
  1. AMZN +$14.08 @ 10:31 UTC 18.06 🟢🟢🟢
  2. NVDA +$12.67 @ 08:09 UTC 18.06 🟢🟢🟢
  3. TSLA -$3.74 @ 08:00 UTC 18.06 🔴
- avgWin $13.38, avgLoss -$3.74 (3.58x Asymmetrie — BIG WIN Day)

## Beobachtungen
1. 🟢🟢 **Bot komplett FLAT seit ~17h25min** — REKORD-Stillstand hält!
2. 🟢 **Balance stabil $866.27** — keine neuen Closes seit 10:31 UTC 18.06
3. 🟢 **HWM marginal -$0.34 DOWN-Shift** ($1,146.34 → $1,146.00) — Recalc-Oszillation setzt sich fort
4. 🟢 **DD% -24.41%** +0.02pp marginal BESSER via HWM DOWN-Shift
5. 🟢 **DEEP-25/26/27 alle OUT wachsend** — Puffer konsolidiert sich
6. 🟢🟢 **MARGIN 100% FREE** — SSH-Trigger cleared
7. 🟢🟢 **Streak 2 WIN** — kein neuer Close seit 10:31 AMZN
8. 🟢 **30d Sharpe -4.92** +0.03 marginal BESSER
9. 🟢 **30d Sortino -5.33** +0.01 marginal BESSER
10. 🟢 **30d Calmar -3.42** stabil
11. 🟢 **Max DD -26.49% @ 17.06** -0.03pp marginal BESSER via HWM DOWN-Shift
12. 🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** (9/11 < 10/11) — stabil seit #2992
13. 🌙 **Deep Night** — 03:56 UTC / 05:56 Berlin, QUIET WINDOW 23:00-08:00 aktiv
14. 🟢 **Standing Rule aktiv** — OBSERVE-MODE, kein Telegram-Notify
15. 🚨 **SECURITY-FUND #2844 unverändert** — GitHub-PAT in 6 .git/config + memory-Files (für Marvin dokumentiert)

## Lessons
- 🟢 **Nichts Neues** — Bot im stabilen FLAT-Mode, marginale HWM-Recalc-Oszillation
- 🟢 **HWM/DD-Recalc konsolidiert sich** — Δ schrumpft weiter (von -$6.79 → -$0.34)
- 🟢 **SSH-Trigger 9/11** stabil seit #2992 (7+ HB-Zyklen)
- 🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** — Bot autonom sicher
- 🟢 **Recovery +2.08pp vom Max DD** intakt (-26.49% → -24.41%)

## Standing Rule
- Marvin 40+ Tage offline → KEIN Telegram-Notify
- ❌ KEIN SSH (Operator nicht verfügbar)
- ✅ OBSERVE-MODE
- 🟢🟢 **Auto-Stop CONDITION NICHT ERFÜLLT** — Bot autonom sicher!
- 🟢🟢 **0 OPEN POS** seit 17h25min — FLAT, kein Risiko
- 🟢🟢 **MARGIN 100% FREE** — SSH-Trigger cleared
- 03:56 UTC / 05:56 Berlin — Night-Modus DEEP, QUIET WINDOW aktiv
- 🚨 **SECURITY: GitHub-PAT in 6 Repos + memory-Files exponiert** — dokumentiert für Marvin
- ❌ **KEIN Telegram-Notify** (Standing Rule: Marvin offline)