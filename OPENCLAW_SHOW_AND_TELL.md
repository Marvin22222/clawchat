# OpenClaw — Show & Tell

**Präsentation für Kollegen**
**Presenter:** Marvin Schwab (AI Solution Engineer)
**Datum:** 09.07.2026

---

# 🎬 1. HOOK (60 Sekunden)

> „Stellt euch vor: Ich habe einen AI-Assistenten, der auf MEINEM eigenen Server läuft, mich über Telegram anschreibt, meine Sprachnachrichten in Echtzeit transkribiert, für mich recherchiert, Code schreibt, meinen Trading-Bot überwacht und mir morgens einen Kaffee-Briefing schickt — alles während ich schlafe."

**Drei Buzzwords zum Mitnehmen:**
1. **Self-hosted** (nicht Cloud-Locked)
2. **Multi-Agent** (nicht ein Assistent — vier spezialisierte)
3. **Persistent Memory** (er erinnert sich morgen an heute)

---

# 🏗️ 2. SETUP-ÜBERSICHT

## Hardware
| Komponente | Spec |
|---|---|
| **Server** | IONOS VPS |
| **CPU** | 6 vCores |
| **RAM** | 8 GB |
| **Storage** | SSD |
| **Container** | Docker (OpenClaw läuft isoliert) |

## Software-Stack
| Layer | Tool |
|---|---|
| **OS** | Linux (Ubuntu) |
| **Runtime** | Docker Container |
| **AI Framework** | OpenClaw 2026.5.2 |
| **Channels** | Telegram, Discord, WhatsApp (optional), Signal, iMessage |
| **AI Models** | MiniMax (M3/M2.7), optional Claude/GPT via API |
| **Memory** | SQLite + Vector DB + File-based (hybrid) |
| **Cron/Scheduling** | Built-in (Cron + Heartbeat) |
| **Custom iOS App** | ClawChat (Flutter) — siehe Punkt 7 |

---

# 🤖 3. MULTI-AGENT-ARCHITEKTUR

**Das ist der Killer-Feature**: Nicht EIN Assistent, sondern **VIER spezialisierte Agents** parallel.

```
                    ┌──────────────────────┐
                    │   Marvin (User)      │
                    │   Telegram: @Marvis  │
                    └──────────┬───────────┘
                               │
              ┌────────────────┼────────────────┐
              │                │                │
              ▼                ▼                ▼
        ┌──────────┐    ┌──────────┐    ┌──────────┐
        │  Marvis  │    │   Cody   │    │ DeepSearch│
        │  (main)  │    │ (coding) │    │ (research)│
        └──────────┘    └──────────┘    └──────────┘
              │                │                │
              └────────────────┼────────────────┘
                               │
                               ▼
                      ┌──────────────────┐
                      │  Shared Memory   │
                      │  Tools/MCPs      │
                      │  Cron-Jobs       │
                      └──────────────────┘
```

| Agent | Rolle | Telegram-Bot |
|---|---|---|
| **Marvis** | Daily Driver, Heartbeat-Überwachung, allg. Assistenz | `@Marvisclaawbot` |
| **Cody** | Coding-Spezialist, Multi-File Refactoring, Tests | `@Urlauber02bot` |
| **DeepSearch** | Langlauf-Recherche, Web-Tiefenbohrungen | `@Marvis_deepsearchbot` |
| **AutoTask** | Hintergrund-Automation, Cron-getrieben | (intern) |

**Live-Demo-Tipp:** „Ich kann Cody sagen ‚schreib mir ein Python-Script für X', während Marvis parallel mit mir redet — und DeepSearch sucht im Hintergrund Quellen."

---

# 🛠️ 4. TOOL-ARSENAL (MCPs + CLI)

**Was den OpenClaw-Stack von „normalem ChatGPT" unterscheidet:** Die Agents haben HÄNDE — sie können Dinge TUN.

## Built-in Tools
- `read`, `write`, `edit`, `apply_patch` — File-Ops
- `exec` — Shell-Befehle ausführen
- `web_search`, `web_fetch` — Internet-Recherche
- `cron` — Scheduled Jobs
- `sessions_spawn` — Sub-Agents starten
- `message` — Nachrichten senden
- `image` — Bildanalyse

## Custom MCPs (Model Context Protocol)
| MCP | Zweck |
|---|---|
| **MiniMax MCP** | web_search mit AI-Zusammenfassung, understand_image für Bildanalyse |
| **Whisper** | Sprachnachrichten → Text (faster-whisper, lokal, medium Model) |
| **GitHub CLI** | Repo-Management, PRs erstellen, Issues |
| **Hybrid Memory Search** | BM25 + Vector-Search über alle Memory-Files |

## CLI-Wrapper
- `gh` — GitHub
- `opencode` — AI Coding Agent (multi-file)
- `colgrep` — Smart Code Search (semantisch)

---

# 🎯 5. DREI LIVE USE-CASES (mit echten Beispielen)

## Use-Case A: 💻 CODING — voiceflow App

**Situation:** Ich will eine iOS-App bauen (Voice-to-Text mit lokalen Whisper-Modellen), hab aber nur abends Zeit am Mac.

**Wie OpenClaw hilft:**
1. **Tagebuch im Kopf:** Ich schicke Cody per Telegram Code-Snippets + Ideen, er macht Issue-Management auf GitHub
2. **Architektur-Specs:** Ich lasse Marvis vor dem Coden einen 400-Zeilen-Spec schreiben, der später Implementation leitet
3. **PR-Pipeline:** Cody pusht Branches, Marvis merged, ich teste auf'm Mac

**Echte Zahlen:**
- 30+ GitHub Issues created (Spec → Implementation → Polish)
- Multi-Model-Architektur designed (Whisper + Parakeet + Breeze ASR)
- 3.000+ Zeilen Swift-Code in 4 Wochen (nur abends + Wochenende)
- 100% Open Source auf GitHub: github.com/Marvin22222/voiceflow

**Live-Demo-Tipp:** Issue-Liste auf GitHub zeigen, einen PR diff zeigen, oder Live eine Frage an Cody stellen.

---

## Use-Case B: 🔍 RECHERCHE — Trading-Bot Strategie

**Situation:** Ich betreibe einen Trading-Bot auf einem Demo-Konto ($12k). Ich will verstehen, warum bestimmte Assets besser performen als andere.

**Wie OpenClaw hilft:**
1. **Daten-Sammlung:** Heartbeat alle 30 Min ruft Dashboard-API ab, schreibt in Memory
2. **Pattern-Recognition:** Marvis analysiert HB-Logs, findet Cluster (z.B. „ETHUSD pain asset")
3. **Lessons-Learned-System:** Jede Erkenntnis wird in `memory/lessons/` als „L#XX" dokumentiert
4. **Research:** DeepSearch durchsucht Reddit/Twitter nach MSTR-Manipulation-Theorien

**Echte Zahlen:**
- 3.600+ Heartbeats seit März
- 50+ dokumentierte Lessons (z.B. „L#37: AMZN cluster risk")
- Backtests: ETHUSD +105%, TSLA 100% WR (klein sample)
- All-time: $1,500+ Profit auf Demo

**Live-Demo-Tipp:** Dashboard zeigen, eine Memory-Session zeigen, oder erklären wie ein Heartbeat funktioniert.

---

## Use-Case C: ✈️ URLAUBSPLANUNG — Italien Roadtrip

**Situation:** Ich + Freundin, 6 Tage, Bayern → Lake Como → Ligurien → zurück. Welche Airbnbs? Wann fahren? Was kostet das?

**Wie OpenClaw hilft:**
1. **Brainstorming:** Ich chatte mit Marvis, er macht Markdown-Tabelle mit Optionen
2. **Recherche:** Web-Search nach „best Airbnbs Varenna lake view", Preise, Reviews
3. **Strukturierung:** Marvis baut eine 6-Tage-Übersicht mit Fahrtzeiten, Unterkunfts-Optionen, Preis-Range
4. **Persistenz:** Das ganze wird als `italy-trip-2026.md` ins Workspace gespeichert — ich kann's am Handy jederzeit abrufen

**Echte Zahlen:**
- 30+ Airbnbs recherchiert mit Links, Preisen, Ratings
- 6-Tage-Route mit Fahrtzeiten kalkuliert
- Datei: 450 Zeilen Markdown, strukturiert nach Stop + Alternativen

**Live-Demo-Tipp:** Die Datei `italy-trip-2026.md` zeigen — das ist das Ergebnis eines 30-Min Brainstorming-Chats.

---

# 🎥 6. LIVE-DEMO-IDEEN (was zeigen?)

## Option 1: Schnell-Demo (5 Min)
1. **Telegram öffnen** → Nachricht an @Marvisclaawbot schicken
2. **Warten auf Antwort** (live!)
3. **Tool-Usage zeigen:** Marvis zeigt transparent, welche Tools er nutzt (web_search, file_read, etc.)

## Option 2: Architektur-Tour (10 Min)
1. **Dashboard zeigen:** Heartbeat-Status, offene Positionen
2. **Memory-Search live:** „Was weißt du über Voiceflow?"
3. **Multi-Agent Switch:** Frage an Cody via Telegram → Antwort in 5 Sek
4. **Cron-Liste:** Zeigen, was alles automatisch läuft

## Option 3: Use-Case Deep-Dive (15 Min)
1. **voiceflow GitHub-Repo** zeigen
2. **Live:** Issue erstellen via Telegram-Sprach-Nachricht
3. **Memory-Files** zeigen (MEMORY.md, lessons/)
4. **Trading-Bot Dashboard** zeigen + einen Heartbeat erklären

---

# 📊 7. CUSTOM iOS APP — ClawChat 🦞

**Bonus-Feature:** Ich hab eine eigene iOS-App gebaut (Flutter), die direkt mit meinem OpenClaw-Gateway spricht.

**Warum?** Telegram ist geil, aber ich will:
- **Thinking-Stream sehen** (was denkt die AI gerade?)
- **Tool-Calls transparent** (welche Datei liest sie? Welches Tool ruft sie?)
- **Multi-Agent Control** (live switch zwischen Marvis/Cody/DeepSearch)
- **Voice-Input** (direkt ins Mikrofon sprechen)
- **Session-History** (alte Chats durchscrollen)

**Features:**
- Real-time WebSocket-Streaming
- Agent Management Screen
- Voice + Image Upload
- Dark/Light Mode
- iOS Keychain für Token-Storage
- Open Source: github.com/Marvin22222/ClawChat

**Live-Demo-Tipp:** Wenn ihr wollt, kann ich die App kurz am Handy zeigen — wir können direkt von meinem iPhone aus eine Frage an Marvis schicken.

---

# ⚖️ 8. EHRLICHE PRO/CON

## ✅ Was OpenClaw richtig gut kann
- **Persistence**: Er erinnert sich. ChatGPT hat nach jedem Chat vergessen.
- **Tool-Use**: Echte Aktionen, nicht nur Text-Generation.
- **Multi-Channel**: Telegram, Discord, iOS-App — überall erreichbar.
- **Customization**: Ich kann Agents, Tools, Prompts komplett customizen.
- **Self-Hosted**: Meine Daten bleiben auf meinem Server.

## ❌ Was es (noch) nicht so gut kann
- **Vision**: Bildanalyse nur via MCP, nicht nativ (MiniMax MCP ist gut aber limitiert).
- **Mobile Push**: Brauche Telegram-Bot, native iOS-Push komplexer.
- **Memory-Embeddings**: Mein node-llama-cpp-Plugin ist grad down, muss ich fixen.
- **Latenz**: Lokale AI = langsamer als GPT-4 (aber MiniMax API ist OK).

---

# 💰 9. KOSTEN-ÜBERSICHT

| Posten | Kosten/Monat |
|---|---|
| **IONOS VPS** (8GB) | ~€10-15 |
| **MiniMax API** | ~€5-20 (je nach Nutzung) |
| **OpenClaw** | Free (Open Source) |
| **Docker** | Free |
| **Telegram Bot API** | Free |
| **GitHub** (Pro für private Repos) | $4/Monat (optional) |
| **Gesamt** | **~€20-40/Monat** |

**Vergleich:** ChatGPT Plus = $20/Monat → kein Tool-Use, keine Persistence, keine Custom-Agents.

---

# 🧠 10. Q&A — ANTIZIPIERTE FRAGEN

## „Warum nicht einfach ChatGPT/Claude?"
> Weil die mir nicht meine Files lesen, nicht meinen Code pushen, nicht meine Cron-Jobs managen, und morgen vergessen was wir heute besprochen haben.

## „Ist das sicher? Was wenn jemand den Server hackt?"
> Gleiche Risiken wie jeder andere selbstgehostete Service. Token werden in iOS Keychain / verschlüsselten Files gespeichert, nicht im Klartext. Bot hat nur Zugriff auf das, was ich ihm explizit gebe.

## „Kann ich das auch aufsetzen?"
> Ja — github.com/openclaw/openclaw. Docker-Image ist fertig. Setup-Zeit: 1-2h für jemanden der Docker kennt. Größte Hürde: API-Keys besorgen (MiniMax, GitHub, Telegram-Bot).

## „Was ist mit Datenschutz? DSGVO?"
> Alle Daten auf meinem Server in Deutschland (IONOS Rechenzentrum Frankfurt). Keine Weitergabe an OpenAI/Google außer den API-Calls, die ich explizit mache.

## „Wie lange hast du gebraucht, um das aufzusetzen?"
> Initial-Setup: 1 Wochenende. Iteration + Multi-Agent-Setup: weitere 2-3 Wochen Feintuning. Voice-Integration: separat (Whisper-Setup ~2h).

## „Was ist der Unterschied zu n8n / AutoGPT / LangChain?"
> OpenClaw ist speziell für „always-on personal assistant" gebaut — nicht für Workflow-Automation (n8n) oder autonome Goal-Seeker (AutoGPT). Fokus: Multi-Channel, persistent memory, multi-agent.

## „Kann das auch meine E-Mails checken?"
> Ja, via IMAP-Connector oder MCP. Ich nutze das selbst noch nicht produktiv, aber technisch möglich.

---

# 🎁 11. TAKEAWAYS für die Kollegen

1. **AI ist nicht mehr nur Chat-Fenster** — es ist ein Agent mit Händen (Tools).
2. **Self-hosted AI ist 2026 real** — kein Hexenwerk mehr.
3. **Memory ist der Killer-Feature** — wer sich erinnert, ist nützlich.
4. **Multi-Agent > Single-Chat** — Spezialisierung schlägt Universal-Assistent.
5. **Eigene Use-Cases > Vendor-Lock-in** — ich kann alles anpassen.

---

# 📚 12. RESOURCES zum Mitnehmen

- **OpenClaw GitHub:** github.com/openclaw/openclaw
- **Mein voiceflow Repo:** github.com/Marvin22222/voiceflow
- **ClawChat iOS-App:** github.com/Marvin22222/ClawChat
- **Mein Trading-Bot:** tradingbot.marvinschwab.de (Demo)
- **Doku:** docs.openclaw.ai
- **MiniMax MCP:** (im OpenClaw Marketplace)

---

# 🎬 13. SCRIPT für die ersten 5 Minuten

> „Hi, ich bin Marvin, AI Solution Engineer. Ich zeig euch heute mein OpenClaw-Setup.
>
> [30 Sek Hook]
>
> Ich hab zu Hause einen Server, auf dem vier AI-Agents laufen. Die können Code schreiben, das Web durchsuchen, mir Sprachnachrichten in Text umwandeln, und das Beste: sie erinnern sich morgen an das, was wir heute besprechen.
>
> [1 Min: Telegram-Demo]
>
> Schaut mal, ich schick jetzt einfach eine Nachricht an meinen Bot...
>
> [Live: Nachricht schicken, Response abwarten]
>
> Seht ihr — er antwortet. Und ihr seht auch, was er denkt und welche Tools er benutzt.
>
> [2 Min: Architektur]
>
> Das hier ist mein Setup — vier Agents, jeder hat seine eigene Telegram-Bot-ID und seine Spezialisierung. Marvis ist mein daily driver, Cody schreibt Code, DeepSearch recherchiert...
>
> [1 Min: Use-Cases]
>
> Was ich damit mache? Coding für meine Apps, Recherche für meinen Trading-Bot, und ja — ich hab damit meinen letzten Italien-Urlaub geplant. Alle Airbnbs, Fahrtzeiten, alles in einer Markdown-Datei, die ich mir am Handy anschauen kann.
>
> [30 Sek: Fragen]
>
> Wer Fragen hat — gerne. Ich kann euch auch zeigen, wie man das selbst aufsetzt, das ist kein Hexenwerk."

---

**Viel Erfolg beim Termin! 🎤**

*— Marvis (für Marvin prepariert am 09.07.2026 09:50 UTC)*