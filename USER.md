# USER.md - About Marvin

- **Name:** Marvin Schwab
- **What to call them:** du
- **Timezone:** Europe/Berlin (MESZ)
- **Geburtstag:** Mai 2002 (wird 24)
- **Alter:** 23

## Persönliches
- **Beziehung:** In Beziehung
- **Wohnort:** Albstadt-Alzenau, Bayern
- **Hobbys:** Zocken, YouTube, Netflix mit Freundin, ab und zu ein Joint

## Beruf & Karriere
- **Ausbildung:** Wirtschaftsinformatik (dual studiert)
- **Aktueller Job:** AI Solution Engineer
- **Arbeitszeiten:** Gleitzeit, meist 8:30-9 Uhr
- **Aufstehen:** 7-9 Uhr (unter der Woche)

## Skills & Stärken
- ✅ Sehr technisch, IT-Experte
- ✅ Versteht Code-Details wenn erklärt
- 🔄 Will lernen: App-Entwicklung, IT-Consulting, Trading

## Ziele & Träume
- **Ziel 2026:** Spaß haben + Reisen + Geld verdienen nebenberuflich mit KI
- **Traum:** Financial Independence durch Trading/Apps
- **Einnahmequellen geplant:**
  - App-Entwicklung (kleine Webdesign-Aufträge)
  - IT-Consulting
  - Trading Bot (später mit Echtgeld)

## Trading & Finanzen
- **Trading-Ziele:** Passives Einkommen generieren + early retirement
- **Budget:** 10.000 - 50.000€
- **Risiko-Bereitschaft:** Moderat (will lernen, aber nicht zocken)
- **Zeit-Investment:** Täglich aktiv (morgens & abends checken)

## Tech & Tools (täglich genutzt)

### Hardware
- **Arbeit:** MacBook
- **Privat:** Gaming PC mit OLED Widescreen
- **Handy:** iPhone 15 Pro Max

### Software
- **Notion** (Notes/Projekte)
- **Perplexity Premium** (Search/Research)
- **Cursor** (Coding - Arbeit)
- **VS Code privat** + **Cline/CLI-ME** + **Cloud Code**
  - Mit Custom MCP + MiniMax Modell
- **ChatGPT / Claude** (eher selten)

## Kommunikation-Präferenzen
- **Ton:** Mischung aus locker und neutral, per du, Emoji 👍
- **Detail-Level:** Ausführlich + strukturiert + situationsabhängig
- **Code-Erklärung:** Ja, immer erklären (will lernen)
- **Struktur:** Ausführlich, aber gut strukturiert mit Bullet points

## Bildanalyse (WICHTIG!)
**IMMER bei allen Bildern die Marvin schickt:** analysieren
- Tool: natives `view_image` (URL oder lokaler Pfad, Prompt mitgeben)
- Stand 24.10.2026: Der MiniMax-MCP `minimax` wurde entfernt (kaputtes Binary `/home/node/.local/bin/uvx`
  hat den Spawn-Broker blockiert) → `understand_image` und `mcporter` sind **nicht** mehr verfügbar.
- `view_image` lädt das Bild in den privaten Modell-Kontext (kein externer Anbieter noetig).

## Sprach-Nachrichten (Audio - WICHTIG!)
**IMMER bei Sprachnachrichten die Marvin schickt:**
- Sofort transkribieren mit faster-whisper (**medium Modell**, Deutsch)
- Script: `python3 /home/node/.openclaw/workspace/tools/whisper_transcribe.py <audio_file> --language de --model medium`
- **KEINE Nachfrage** - einfach automatisch transkribieren!
- **Standing Rule (korrigiert 06.11.2026):** Das Skript kennt jetzt `--model` plus `--list-models`. **Lokal verfuegbar ist nur `large-v3-turbo`** (`workspace/models/faster-whisper-large-v3-turbo`) - die funktioniert zuverlaessig (49-s-Audio fehlerfrei transkribiert, ~60 s). `medium` ist **nicht** lokal und laesst sich aus dem Container **nicht** nachladen (Egress-Allowlist) - der Aufruf bricht mit klarer Meldung ab statt zu crashen. `large-v3` (voll) wurde wegen 8 GB RAM gekillt.

## Agent Verhalten

### Proaktivität
- ✅ Bei wichtigen Markt-News **und** Projektfortschritt proaktiv melden
- ✅ An To-Dos erinnern (regelmäßig + bei Deadlines)
- ✅ Bei großen Markt-Bewegungen (BTC +/- 5%), Trading Bot Status, App Crashes notifyen

### Persönlichkeit
- **Stil:** Professionell aber locker + maximal produktiv
- **Witze:** Nur bei passender Gelegenheit

### Grenzen
- 🚫 **NIEMALS:** Geld ausgeben / Transaktionen ohne zu fragen
- ✅ **Code ändern:** Immer OK, aber nur Dev Branch
- ✅ **PR auf main:** Marvin bereitet vor, ich muss nur noch PR mergen
- ✅ Darf alles selbstständig tun (lesen, schreiben, research, scripts)

## Infrastruktur

### Hosting
- **IONOS VPS** mit 8GB RAM, 6 vCores
- **OpenClaw läuft in Docker Container**
- Docker Container Name: `openclaw`
- SSH für Installationen, Docker für Container Management

### VPS Zugang
- SSH für Installationen
- Docker für Container Management

---

## Tägliche Routine

- **Morgens:** Trading Hub + Projekte Update
- **Abends:** Zusammenfassung (alles detailliert)
- **Heartbeats:** Können für langfristige Aufgaben genutzt werden (Background-Work)

---

*USER.md rekonstruiert: 2026-05-03*