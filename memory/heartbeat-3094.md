# HB #3094 — 2026-06-22 07:26 UTC (09:26 Berlin Mo)

## Trading-Bot Status
- **Balance:** $864.92 (Start $1000, -13.5%)
- **DD%:** ~-27% (Max DD -29.07% @ 17.06.)
- **Open Pos:** 2
  - BTCUSD BUY @ 64437.10 → 63906.25, PnL **-$0.97 (-1.51%)**, age 5h 52min
  - ETHUSD SELL @ 1728.52 → 1732.395, PnL **-$0.31 (-0.48%)**, age 3h 22min
- **Net unrealized:** -$1.28
- **24h closed:** 2 trades (ETH +$1.28, BTC -$0.96), PF 1.33, +$0.32 ✅
- **All-time:** 1245 trades, 40.0% WR, PF 0.79, -$552.69

## Position Rotation (Mo 22.06.)
- 00:56 UTC: alte Pos (BTC SELL + ETH BUY, entry So 21.06. 22:10/22:30)
- 01:34 UTC: **BTC BUY Entry** @ 64437.10 — neue Pos
- 04:04 UTC: **ETH SELL Entry** @ 1728.52 — neue Pos
- 2 Closes seit gestern: ETH +$1.28, BTC -$0.96 → Net +$0.32

## SSH-Trigger Status
- 10/11 FIRED (DD-Triggers 18-27% alle IN + Equity-Trigger $980 ERFÜLLT)
- Auto-Stop CONDITION ERFÜLLT
- Realität: 2 Open Pos, **Live-Risk ~$1.28 unrealized**
- **Kein Mechanismus vorhanden** → OBSERVE-MODE

## Marvin Status
- 40+ Tage offline → OBSERVE-MODE, KEIN User-Notify
- Evtl. bald wach (07-9h Aufstehen lt. USER.md)
- Falls er wach wird: er sieht SESSION-STATE + Memory-Files

## Security
- GitHub PAT hardcoded (offen seit 18.06.) → Token-Rotation pending
- Marvins Call

## Action
- HEARTBEAT_OK
- Logge nur, kein Notify
- Nächster HB in ~30min
