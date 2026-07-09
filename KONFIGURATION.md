# ⚙️ Konfiguration & Setup

## 📋 Inhaltsverzeichnis

1. [Environment Variables](#environment-variables)
2. [Verfügbare Assets](#verfügbare-assets)
3. [Beispiel-Konfigurationen](#beispiel-konfigurationen)
4. [Railway Deployment](#railway-deployment)
5. [Logs & Performance-Analyse](#logs--performance-analyse)

---

## 🔧 Environment Variables

### Separate Variablen (empfohlen)

Der Bot verwendet separate Variablen für Aktien und Krypto:

```env
# API-Zugangsdaten
# Demo-API (kein echtes Geld):
API_BASE=https://demo-api-capital.backend-capital.com
# Oder Live-API (echtes Geld):
# API_BASE=https://api-capital.backend-capital.com

API_KEY=dein_api_key
IDENTIFIER=dein_identifier
PASSWORD=dein_passwort

# Assets (separate Variablen)
STOCKS=TSLA,NVDA,AMD,META,AMZN
CRYPTO=BTCUSD,ETHUSD,ETH

# Trading-Parameter
LIVE_TRADING=false  # false = Keine zusätzlichen Sicherheitschecks, true = Mit Sicherheitschecks + Bestätigung
WAIT_TIME=30  # Sekunden zwischen Updates (Mo-Fr und wenn Aktien vorhanden)
WAIT_TIME_CRYPTO_WEEKEND=120  # Sekunden zwischen Updates am Wochenende (nur Krypto, spart Server-Ressourcen)
NUM_CANDLES=999
LOG_FILE=trading_bot.log
```

**Wichtig:**
- **`API_BASE`** bestimmt ob Demo-API oder Live-API (echtes Geld)
- **`LIVE_TRADING=false`** bedeutet nur: Keine zusätzlichen Sicherheitschecks beim Start
- **Trades werden IMMER ausgeführt** (auf Demo-Konto wenn Demo-API, auf Live-Konto wenn Live-API)

**Vorteile:**
- ✅ Klare Trennung zwischen Aktien und Krypto
- ✅ Einfacher zu verwalten
- ✅ Weniger Fehleranfällig

---

## 📊 Verfügbare Assets

### Aktien (5x Leverage)

**Tech-Aktien** (unterliegen Korrelationslimit: max. 2 gleichzeitig):
- **TSLA** - Tesla Inc.
- **NVDA** - NVIDIA Corporation
- **AMD** - Advanced Micro Devices
- **META** - Meta Platforms (Facebook)
- **AMZN** - Amazon.com Inc.

**Weitere Aktien** (kein Korrelationslimit):
- **AAPL** - Apple Inc.

**Trading-Zeiten**: Mo-Fr, 9:00-12:00 / 15:30-18:00 CEST

### Krypto (2x Leverage, 24/7)

**Verfügbare Krypto-Symbole:**
- **BTCUSD** - Bitcoin (empfohlen)
- **BTC** - Bitcoin (Alternative)
- **ETHUSD** - Ethereum (empfohlen)
- **ETH** - Ethereum (Alternative)
- **ETHEREUM** - Ethereum (Alternative)
- **BITCOIN** - Bitcoin (Alternative)

**Trading-Zeiten**: 24/7 (auch am Wochenende)

---

## 📝 Beispiel-Konfigurationen

### Nur Aktien
```env
STOCKS=TSLA,NVDA,AMD,META,AMZN
CRYPTO=
```
- Bot handelt nur Aktien (Mo-Fr, 9:00-12:00 / 15:30-18:00 CEST)
- Wochenende: Bot pausiert komplett

**Mit Apple:**
```env
STOCKS=TSLA,NVDA,AMD,META,AMZN,AAPL
CRYPTO=
```

### Nur Krypto
```env
STOCKS=
CRYPTO=BTCUSD,ETHUSD,ETH
```
- Bot handelt nur Krypto (24/7)
- Keine Wochenend-Pause

### Gemischt (empfohlen)
```env
STOCKS=TSLA,NVDA,AMD,META,AMZN
CRYPTO=BTCUSD,ETHUSD,ETH
```
- Bot analysiert alle 8 Assets parallel
- Aktien: Mo-Fr, 9:00-12:00 / 15:30-18:00 CEST
- Krypto: 24/7 (auch am Wochenende)
- Wählt beste Signale aus (max. 2 Aktien + 1 Krypto = 3 Positionen)

**Mit Apple:**
```env
STOCKS=TSLA,NVDA,AMD,META,AMZN,AAPL
CRYPTO=BTCUSD,ETHUSD,ETH
```
- Bot analysiert alle 9 Assets parallel (6 Aktien + 3 Krypto)

### Für Anfänger (Demo-Test)
```env
STOCKS=TSLA
CRYPTO=
LIVE_TRADING=false
```

### Für Live-Trading (nach Demo-Test)
```env
STOCKS=TSLA,NVDA,AMD,META,AMZN,AAPL
CRYPTO=BTCUSD,ETHUSD,ETH
LIVE_TRADING=true
```

---

## 🚂 Railway Deployment

### Voraussetzungen

1. **Railway Account**: Erstelle einen Account auf [railway.app](https://railway.app)
2. **GitHub Repository**: Bot sollte auf GitHub sein (für Railway-Integration)
3. **Environment Variables**: Bereite alle `.env` Variablen vor

### Deployment-Schritte

#### 1. Projekt auf Railway erstellen

1. Gehe zu [railway.app](https://railway.app)
2. Klicke auf **"New Project"**
3. Wähle **"Deploy from GitHub repo"**
4. Wähle dein Repository aus
5. Railway erkennt automatisch Python-Projekt

#### 2. Environment Variables setzen

In Railway Dashboard:
1. Gehe zu deinem Service
2. Klicke auf **"Variables"** Tab
3. Füge alle Variablen hinzu:

```env
# Demo-API (empfohlen für Testing - kein echtes Geld):
API_BASE=https://demo-api-capital.backend-capital.com
# Oder Live-API (echtes Geld - nur nach ausreichendem Testing!):
# API_BASE=https://api-capital.backend-capital.com

API_KEY=dein_api_key
IDENTIFIER=dein_identifier
PASSWORD=dein_passwort
STOCKS=TSLA,NVDA,AMD,META,AMZN,AAPL
CRYPTO=BTCUSD,ETHUSD,ETH
LIVE_TRADING=false
NUM_CANDLES=999
WAIT_TIME=30
WAIT_TIME_CRYPTO_WEEKEND=120  # Längeres Intervall am Wochenende (nur Krypto)
LOG_FILE=trading_bot.log
```

**⚠️ WICHTIG**: 
- **Demo-API**: `API_BASE=https://demo-api-capital.backend-capital.com` (kein echtes Geld) → **Empfohlen für Testing**
- **Live-API**: `API_BASE=https://api-capital.backend-capital.com` (echtes Geld!) → **Nur nach ausreichendem Testing!**
- **`LIVE_TRADING=false`**: Keine zusätzlichen Sicherheitschecks (empfohlen für Demo-Testing)
- **`LIVE_TRADING=true`**: Mit Sicherheitschecks + manuelle Bestätigung (empfohlen für Live-Trading)
- **Trades werden IMMER ausgeführt** - die API bestimmt ob Demo oder Live!

#### 3. Logs ansehen

**In Railway Dashboard:**
1. Gehe zu deinem Service
2. Klicke auf **"Logs"** Tab
3. Siehst alle Console-Outputs in Echtzeit

**Logs herunterladen:**
```bash
# Via Railway CLI
npm i -g @railway/cli
railway login
railway link
railway logs --output logs.txt
```

**Oder:** Persistent Volume für dauerhafte Speicherung (empfohlen)

---

## 📊 Logs & Performance-Analyse

### Automatische Log-Struktur

Der Bot erstellt automatisch strukturierte Logs:

```
logs/
├── trades/
│   ├── trades_all.csv          # Alle Trades (CSV)
│   └── trades_YYYY-MM-DD.jsonl # Tägliche Trade-Logs
├── metrics/
│   ├── metrics_daily_all.csv    # Tägliche Metriken
│   └── metrics_weekly_all.csv  # Wöchentliche Metriken
├── daily/
│   └── metrics_YYYY-MM-DD.json # Tägliche Metriken (JSON)
├── weekly/
│   └── metrics_YYYY-WXX.json   # Wöchentliche Metriken (JSON)
└── reports/
    ├── performance_report_*.txt # Text-Reports
    └── performance_report_*.json  # JSON-Reports
```

### Performance-Analyse nach 2 Wochen

```bash
python3 analyze_performance.py
```

**Output:**
- Text-Report: `logs/reports/performance_report_*.txt`
- JSON-Report: `logs/reports/performance_report_*.json`

**Der Report enthält:**
- Basis-Performance (Win-Rate, Profit Factor, etc.)
- Performance pro Asset
- Performance pro Exit-Reason
- Tägliche Entwicklung
- Empfehlungen für Verbesserungen

---

## ⚠️ Wichtige Hinweise

1. **Korrelationslimit**: Max. 2 Tech-Aktien gleichzeitig
2. **Krypto-Limit**: Max. 1 Krypto-Position gleichzeitig
3. **Gesamt-Limit**: Max. 3 Positionen insgesamt
4. **Krypto-Leverage**: Nur 2x verfügbar (nicht 5x!)
5. **Asset-Namen**: Verwende exakte EPIC-Namen (z.B. "BTCUSD" nicht "BTC-USD")
6. **API-Zugangsdaten**: Niemals im Code speichern, immer `.env` verwenden
7. **Live-Trading**: Nur nach ausreichendem Demo-Testing aktivieren

---

## 🔄 Migration von alter Konfiguration

**Alt (gemischt):**
```env
SYMBOLS=TSLA,NVDA,AMD,META,AMZN,BTCUSD,ETHUSD,ETH
```

**Neu (separat):**
```env
STOCKS=TSLA,NVDA,AMD,META,AMZN,AAPL
CRYPTO=BTCUSD,ETHUSD,ETH
```

**Hinweis:** Die alte `SYMBOLS` Variable wird nicht mehr verwendet, aber der Code erstellt automatisch `SYMBOLS = STOCKS + CRYPTO` für die Hauptschleife.
