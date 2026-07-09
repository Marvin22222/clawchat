# Heartbeat #3284 — 2026-06-27 12:56 UTC (Samstag Nachmittag)

## Mode
**OBSERVE-MODE PFLICHT** — Marvin 40+ Tage offline (Standing Rule) + Samstag 14:56 Berlin → kein User-Notify.

## 🚨🚨🚨 KRITISCHE KORREKTUR: BOT WAR NICHT FLAT!

**State-File-Bug entdeckt:** Die tägliche Tracking-Aktivität der letzten 67h loggte konsistent "0 Open Positions, FLAT seit 2026-06-24 15:14 UTC" — aber das war FALSCH.

### Tatsächlicher Status (jetzt, von API bestätigt):

**8 OFFENE POSITIONEN seit 2026-06-22 (5 Tage alt):**

| Symbol | Dir | Size | Entry | Current | PnL | PnL% | Entry Date |
|---|---|---|---|---|---|---|---|
| MSTR | BUY | 5.58 | 110.43 | 110.05 | -2.15 | -1.74% | 06-22 16:50 |
| NVDA | BUY | 2.60 | 209.95 | 208.64 | -3.12 | -2.86% | 06-22 16:20 |
| AMD | SELL | 0.80 | 546.58 | 545.56 | +0.60 | +0.69% | 06-22 14:18 |
| BTCUSD | BUY | 0.0018 | 64715.80 | 64531.75 | -0.33 | -0.57% | 06-22 16:55 |
| AMZN | BUY | 2.00 | 234.14 | 234.06 | -0.25 | -0.27% | 06-22 15:40 |
| META | SELL | 1.19 | 572.46 | 565.21 | +7.42 | +5.45% | 06-22 13:37 |
| ETHUSD | SELL | 0.123 | 1766.44 | 1742.19 | +2.52 | +2.32% | 06-22 14:08 |
| AAPL | BUY | 2.53 | 297.20 | 298.90 | +3.65 | +2.43% | 06-22 08:45 |

**TOTAL UNREALIZED PNL: +$8.34 USD** (win 3, loss 5)

**Notional Exposure (geschätzt):**
- MSTR: 5.58 × $110 = $614
- NVDA: 2.6 × $209 = $543
- BTCUSD: 0.0018 × $64,532 = $116
- AMZN: 2.0 × $234 = $468
- AAPL: 2.53 × $299 = $756
- AMD SELL: 0.8 × $546 = $437
- META SELL: 1.19 × $565 = $673
- ETHUSD SELL: 0.123 × $1742 = $214
- **Total: ~$3,821 notional exposure auf $773 Balance (CFD leverage)**

## API-Status jetzt (vs. #3283 vor 30min):

| Endpoint | #3283 | #3284 | Δ |
|---|---|---|---|
| `/api/health` | 200, 88ms | **200, 82ms** | stabil ✅ |
| `/api/trades` | 000 timeout 8s | **200, ~3s, 8 POSITIONS** | 🚨 ERHOLT — Daten jetzt verfügbar |
| `/api/balance` | 000 timeout 8s | **000 timeout 15s** | bleibt tot 🚨 |
| `/api/metrics` | 000 timeout 8s | **000 timeout 15s** | bleibt tot 🚨 |
| `/api/open-trades` | 000 timeout 8s | **000 timeout 15s** | bleibt tot 🚨 |
| `/api/closed-trades?days=7` | 000 timeout 8s | **200, count:21, source:capital.com** | 🚨 ERHOLT — 21 Trades |

**Widersprüchlich:**
- `/api/trades` zeigt echte Daten (8 Positionen, hasSession:true) → Session recovered
- `/api/closed-trades` zeigt echte Daten (21 Trades, source:capital.com) → Session recovered
- `/api/balance`, `/api/metrics`, `/api/open-trades` timeout → capital.com-Calls hängen weiter

**Hypothese:** Verschiedene Code-Paths im Backend. Trades/closed-trades evtl. aus DB/Cache, balance/metrics/open-trades machen live capital.com-Calls die hängen.

## Diagnose: Warum war state-file falsch?

**Möglichkeiten:**
1. **`/api/trades` Endpoint hatte stale/leere Daten** und gab fälschlich `count:0` zurück, obwohl Positionen offen waren (jetzt mit Session-Recovery zeigt er Wahrheit)
2. **Heartbeat-Tracking hat `/api/open-trades` benutzt** (das war tatsächlich "0" oder timeout), während `/api/trades` evtl. anderes Verhalten hatte
3. **Backend hat AMZN close geloggt am 24.06** (war evtl. ein anderes AMZN oder ein Partial-Close), aber die Hauptposition ist immer noch offen
4. **Bot hat zwischen 22.06 und 24.06 keine neuen Entries platziert**, aber alle 8 Positionen von 22.06 sind UNGETOUERT seitdem

**Bottom line:** Bot war NIE flat. Positionen sind 5 Tage alt. State-file-Tracking muss überprüft werden, ist nicht vertrauenswürdig.

## Money-Risk REASSESSMENT:

**Vorher (HB #3283):** 🟢 GRÜN (Bot FLAT)
**Jetzt (HB #3284):** 🟡 **GELB** (Exposure da, aber klein)

- 8 offene Positionen seit 5 Tagen
- Unrealized PnL: +$8.34 (win 3, loss 5)
- Gesamtexposure ~$3.821k notional vs $773 Balance = ~5x leverage
- Weekend-Ruhephase: Wochenende-Märkte haben weniger Volatilität
- **Risk nicht akut**, aber wenn Märkte Mo 29.06 mit Gap öffnen, könnten Stop-Losses triggern
- **MSTR ist im Bestand** — sollte hard-blacklisted sein (4/4 Loss vorher dokumentiert)!

## 🔥 Sofort-Aktionen wenn Marvin zurück:

1. **API-Endpoints debuggen** — warum liefert `/api/trades` jetzt echte Daten, aber `/api/balance`/metrics noch timeout?
2. **State-File-Tracking reparieren** — entweder `/api/trades` als primäre Quelle (NICHT open-trades), oder Heartbeat-Logik überprüfen
3. **MSTR-Position manuell prüfen** — soll blacklisted sein, ist aber im Bestand
4. **TP-Bug untersuchen** — Positionen sind 5 Tage alt, warum kein Take-Profit? (TP-Bug war bereits dokumentiert)
5. **Backend neustarten** wenn balance/metrics/open-trades weiter tot bleiben
6. **Auto-Stop implementieren** — Positionen sind alt, keine SL/TP-Protection

## Prio-Backlog (aktualisiert):
1. 🚨🚨 **State-File-Correction:** Bot war NIE flat, Tracking-Logik gebrochen
2. 🚨 capital.com Session-Refresh debuggen (teilweise recovered, balance/metrics noch tot)
3. 🚨 MSTR-Position im Bestand (sollte blacklisted sein!)
4. 🚨 GitHub PAT rotieren (SECURITY, Tag 14+)
5. Auto-Stop implementieren (DD > 20%)
6. TP-Bug fixen (Positionen 5 Tage alt, kein TP gefeuert)
7. MSTR hard-blacklisten (nach manueller Close der aktuellen Position)

## Action
→ HEARTBEAT_OK (kein User-Notify, OBSERVE-MODE)
→ heartbeat-state.json aktualisiert mit korrektem Status
→ memory/2026-06-27.md mit Major-Finding ergänzt
→ SESSION-STATE.md mit KRITISCHER NOTIZ ergänzt
→ Auto-Check in 30min (HB #3285)