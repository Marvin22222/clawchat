# Railway Deployment & Logging Setup

Dieses Dokument erklärt, wie du den Trading Bot auf Railway deployen kannst und dabei **sicherstellst, dass deine Log-Dateien (CSV/JSON) nicht verloren gehen**.

## Das Problem: "Ephemeral Filesystem"

Railway verwendet (wie Docker) ein sogenanntes **flüchtiges Dateisystem**. Das bedeutet:
1. Der Bot kann Dateien erstellen (wie `logs/strategy_decisions.csv`).
2. **ABER**: Sobald du ein Update pushst oder der Bot neu startet, wird der Server komplett neu aufgesetzt. **Alle lokalen Dateien werden gelöscht.**

Für deinen Use-Case (Langzeit-Analyse der Strategie) ist das schlecht. Wir brauchen eine dauerhafte Speicherung.

## Die Lösung: Railway Volumes

Wir nutzen ein **Railway Volume**. Das ist wie ein USB-Stick, der an deinen Server angeschlossen wird. Alles, was dort gespeichert wird, überlebt Neustarts und Updates.

### Schritt-für-Schritt Anleitung

#### 1. Projekt auf Railway erstellen
1. Gehe auf [Railway.app](https://railway.app)
2. Erstelle ein "New Project" -> "Deploy from GitHub repo"
3. Wähle dein Repository aus.

#### 2. Volume hinzufügen
1. Klicke im Railway-Dashboard auf deinen Service (den Trading Bot).
2. Gehe zum Tab **"Volumes"**.
3. Klicke auf "New Volume" (oder "Add Volume").
4. **WICHTIG**: Mount Path eingeben.
   * Mount Path: `/app/data` (oder `/data`)

#### 3. Environment Variable setzen
Damit der Bot weiß, dass er in das Volume schreiben soll, müssen wir ihm den Pfad sagen.

1. Gehe zum Tab **"Variables"**.
2. Füge eine neue Variable hinzu:
   * **LOG_DIR**: `/app/data/logs` (muss zum Mount Path passen!)

   *Beispiel: Wenn dein Volume auf `/app/data` gemountet ist, dann speichere die Logs am besten in einem Unterordner `/app/data/logs`.*

#### 4. Deployen
Railway wird den Bot neu starten. Ab jetzt werden alle CSVs und JSONs im Volume gespeichert.

---

## Wie komme ich an die Daten? (Download & Analyse)

Da die Daten jetzt auf dem Server liegen, kannst du sie nicht einfach im Explorer öffnen. Du hast zwei Möglichkeiten:

### Methode A: Railway CLI (Empfohlen)
Installiere die Railway CLI auf deinem PC: `npm i -g @railway/cli`

Dann kannst du Dateien herunterladen:
```bash
# Login (einmalig)
railway login

# Projekt auswählen
railway link

# Dateien herunterladen (Beispiel)
# Zuerst Volume-Inhalt auflisten
railway run ls -R /app/data

# Datei kopieren (Technik: cat und Pipe) -> leider hat Railway kein direktes 'cp'
# Alternativ: Nutze das Railway Dashboard für schnelle Checks.
```

*Hinweis: Der direkte Download von Volumes ist bei Railway noch etwas umständlich. Viele nutzen dafür Workarounds oder Methode B.*

### Methode B: Live-Logs im Dashboard (Einfacher für den Anfang)
Wir haben den Bot so programmiert (`logger_config.py`), dass er **JSON-Logs** direkt in die Konsole schreibt.
1. Im Railway Dashboard auf den Service klicken.
2. Tab "Logs" öffnen.
3. Du siehst dort alle Entscheidungen live.
4. Du kannst diese Logs durchsuchen oder (bei manchen Plänen) exportieren.

### Methode C: Externe Datenbank (Profi-Lösung)
Wenn du es wirklich ernst meinst, sollten wir die Daten nicht in CSVs, sondern in eine Datenbank (PostgreSQL) schreiben. Railway bietet das mit einem Klick an ("Add Database").
* **Vorteil**: Du kannst mit SQL abfragen ("Zeige alle Trades mit RSI > 70").
* **Nachteil**: Etwas mehr Code-Aufwand (bot müsste SQL sprechen statt CSV).

## Zusammenfassung für dich
Für den Start:
1. Nutze das **Railway Volume** (`/app/data`).
2. Setze `LOG_DIR` auf `/app/data/logs`.
3. Wenn du die CSVs analysieren willst, musst du sie über die Railway CLI oder Tricks (z.B. ein kurzes Python-Script, das sie per Mail sendet) rausholen.

## NEU: Dashboard Deployment (Mit Live-Daten aus Volume)

Da du jetzt ein React-Dashboard hast, kannst du den Bot so einstellen, dass er beides ausführt:
1. Den Trading-Algorithmus
2. Den Web-Server für das Dashboard

### Einrichtung
1. Gehe in deinem Railway-Projekt auf **Settings** -> **Build & Deploy**.
2. Ändere den **Start Command** zu: `sh start.sh`
3. Stelle sicher, dass unter **Variables** `PORT` auf `5000` gesetzt ist (bzw. Railway weist einen Port zu, Flask nutzt diesen). 
   * *Hinweis: dashoard_server.py sollte os.getenv('PORT') nutzen, ich habe das im Code angepasst.*
4. Railway wird jetzt eine öffentliche URL bereitstellen (Domain). Öffne diese, um dein Dashboard zu sehen!

Weil `LOG_DIR` auf das Volume zeigt, liest das Dashboard die Daten direkt live aus dem Volume.
