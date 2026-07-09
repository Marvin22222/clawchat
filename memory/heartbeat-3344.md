# Heartbeat #3344 — 2026-06-29 17:35 UTC (19:35 Berlin Mo)

## 🚨🚨 BACKEND DOWN ~2h — Telegram msg 4784 gesendet an Marvin

**Mode:** ACTIVE-USER (Marvin seit 13:51 UTC online, ~3h45min, keine Antwort)
**Notify:** ✅ YES — Telegram msg 4784 (chat 6356319296) — REDUNDANT ALERT zu msg 4783 (17:05)

## API-Status (17:35 UTC, +30min seit HB #3343 um 17:05)
- /api/health → **502** ❌ (cf-ray: a136b04d9f2333e8-FRA, server: cloudflare)
- /api/trades → **502** ❌
- /api/balance → **502** ❌
- /api/metrics → **502** ❌
- /api/closed-trades → **502** ❌
- GET / → **502** ❌
- DNS OK, Cloudflare→Origin = **Origin-Service DOWN seit ~2h**

## Downzähler (kumulativ)
- HB #3340 (15:35) Down-Start detektiert
- HB #3341 (16:05) +30min
- HB #3342 (16:35) +60min
- HB #3343 (17:05) +90min → Telegram msg 4783 gesendet
- **HB #3344 (17:35) +120min = 2h komplett blind → Telegram msg 4784 redundant**

## 🚨 7 OPEN POS (last known HB #3339 um 15:05 = 2h30min alt!)
- MSTR BUY @ 86.79 → -$3.91 (-7.36%) — **größter Verlierer**
- BTCUSD SELL @ 59772.4 → +$0.85 (+2.03%)
- AMD BUY @ 513.83 → -$0.31 (-0.59%)
- ETHUSD BUY @ 1572.76 → -$0.89 (-1.32%) [SELL→BUY flip]
- NVDA BUY @ 194.22 → -$0.01 (-0.02%) [SELL→BUY flip]
- TSLA BUY @ 396.38 → -$0.04 (-0.06%)
- META BUY @ 566.31 → -$2.12 (-2.56%)
- Notional ~$1,800 auf $753 Balance (~2.4x Hebel)
- 6/7 Long = directional bull-bet
- TP/SL-Logic läuft im Backend → wenn tot, KEIN Auto-Close!

## Money-Risk: 🔴 KRITISCH (unverändert)
- Backend 2h down + 7 open Pos + Auto-Stop HARD fehlt
- Marvin antwortet seit 3h30min nicht auf 14:05-Frage
- US-Markt 16:30-23:00 UTC offen → Volatilität weiter hoch
- DD% from $1000 = **-25.26%** (last known) → Auto-Stop CONDITION weiter erfüllt
- capital.com Session-Token lokal gültig bis nächste Bot-Iteration → EXPIRIED mit Backend

## Decision-Timeout Marvin
- 14:05 Frage (3 Optionen: Auto-Stop / Pause / Beobachten) = **3h30min ohne Antwort**
- Telegram msg 4783 (17:05) — Marvin hat in 30min nicht reagiert
- Telegram msg 4784 (17:35) jetzt redundant raus — wenn er die 4783 nicht gesehen hat, sieht er vielleicht 4784
- Eskalation: 4. HB in Folge mit gleicher Notfall-Lage — kritisch

## Erforderliche Marvin-Aktion DRINGEND (sofort!)
1. 🚨🚨 **capital.com App/Web öffnen** → 7 Pos manuell prüfen, server-side SL setzen falls nicht schon
2. 🚨 **Railway-Dashboard** öffnen → Service-Status, Container restarten, Logs prüfen
3. 🚨 **Antwort auf 14:05-Frage** (Auto-Stop einbauen = Prio 1, 14+ Tage überfällig)

## Was ich kann vs. nicht
- ✅ Telegram alerts senden (gerade gemacht: msg 4784)
- ✅ Memory + SESSION-STATE pflegen (laufend)
- ✅ API-Status monitoren (alle 30min)
- ❌ Kein SSH/Railway-Zugang — nur Marvin kann restarten
- ❌ Kein direkter capital.com API-Zugang (würde Login + Sessions brauchen)
- ❌ KEIN Auto-Stop im Backend implementiert (Prio-1 seit 14+ Tagen)

## Standing Rule: ACTIVE-USER-MODE aktiv
- marvinOnline: true (seit 13:51 UTC, ~3h45min)
- Notify bei State-Change > $5 oder DD-Change > 0.5% — aber keine State-Change möglich wenn DOWN
- OHNE Backend: kein State, kein Auto-Notify — nur manuelle Telegram-Eskalation

## Notizen
- Telegram rich-messages enabled (Standing Rule, seit 14:21 UTC)
- Diese HB nutzt **plain text** für Telegram-Kompatibilität (Markdown-Tables fallen sonst zusammen)
- Outage-Auswirkung: capital.com Broker hat vermutlich server-side TP/SL als Default-Wert
  - Falls JA: Pos werden dort gemanaged, Backend-Down = nur lokaler State fehlt, kein Geld-Verlust
  - Falls NEIN: Pos laufen unkontrolliert, **Worst Case: Equity-Drain über mehrere Tausend Dollar**
- Memory-Search-Provider weiter DOWN (kein llama-cpp) → BM25-only workaround hält
- 19:35 Berlin Mo → typical Feierabend-Time für Marvin, Antwort-Wahrscheinlichkeit höher als in 2h HB-Loop

→ HEARTBEAT mit CRITICAL NOTIFICATION (Telegram 4784, cron-event)
