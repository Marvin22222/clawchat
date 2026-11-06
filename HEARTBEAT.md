# Heartbeat-Checkliste (kanonisch, Stand 06.11.2026)

> Gilt fuer `heartbeat:main` (Tag-Fenster 07:00-22:00 Berlin) und `heartbeat:night` (23:00-07:00 Berlin).
> Delta-Datei: `/home/node/.openclaw/workspace/memory/heartbeat-delta.json`
> Archiv der frueheren Log-Treadmill-Fassung: `memory/archive/heartbeat-treadmill/HEARTBEAT-rev173.md`.

## 0. Grundregel: NUR NEUES melden
- Lies `/home/node/.openclaw/workspace/memory/heartbeat-delta.json` (Schluessel -> zuletzt gemeldeter Messwert).
- Melde einen Befund **nur**, wenn er neu ist oder sich der Messwert geaendert hat.
- Ist alles unveraendert: antworte mit **NO_REPLY**. Sonst nichts. Kein Log-Append.
- Schreibe die Delta-Datei **nur** dann, wenn du etwas gemeldet hast (je Schluessel den neuen Messwert).
- KEINE Selbstberichte, KEINE Slot-/Revisions-/Dauer-Statistik, KEINE "Merksatz X bestaetigt sich", KEIN git commit.
- Nacht-Fenster: nur TradingBot + System + Cron-Fehler. Kein PENDING-Check, keine Memory-Pflege.

## 1. Trading Bot (wichtigster Check)
- Health: `curl -s --max-time 8 --noproxy '*' http://127.0.0.1:18000/api/health`
  erwartet: `{"service":"trading-bot-api","status":"ok"}`
  **Port 8000 ist der Coolify-Proxy (dort 404) - nicht verwenden.**
- Metriken: `http://127.0.0.1:18000/api/metrics` und `/api/closed-trades?days=2`
  -> **401 "Nicht angemeldet" ist der Normalfall**, weil `DASHBOARD_PASSWORD` fehlt (bekanntes offenes Item).
     401 ist **kein** meldepflichtiger Befund. Nur melden bei Auth-Status-Wechsel (401<->200) oder 5xx.
- Melde nur: health != ok, HTTP 5xx, oder Auth-Status-Wechsel.

## 2. System
- RAM: MemAvailable < 800 MiB oder Swap > 50 % belegt -> melden
- Disk: / > 85 % -> melden
- Gateway laeuft: `curl -s -o /dev/null -w '%{http_code}' --max-time 5 http://127.0.0.1:18789/`
  -> unerwarteter Code (nicht 200/302/401) -> melden.
  **KEIN `docker ps`** - auf diesem Host existiert keine docker-CLI. Der Check war tot.

## 3. Cron & Memory (nur im Tag-Fenster)
- `openclaw cron list --json`: Jobs mit `status=error` oder `consecutiveErrors > 0` -> melden (Jobname + Fehlertext).
- `memory/YYYY-MM-DD.md` existiert fuer heute? nein -> anlegen (eine Zeile).
- PENDING-Items aelter als 48 h: nur melden, wenn sich Anzahl oder aeltester seit dem letzten Lauf geaendert hat.

## Meldeformat
Max 5 Zeilen, pro Befund eine Zeile: **Was / Messwert / Empfehlung**. Kein Kontext, kein "alles gruen"-Block.
