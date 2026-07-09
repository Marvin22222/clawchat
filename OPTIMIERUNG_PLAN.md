# 🚀 ApiBot Optimierung - Tonight's Plan

## 📊 Aktueller Stand (Tryout war live)

### Railway Config:
- **CRYPTO**: BTCUSD, ETHUSD
- **STOCKS**: TSLA, NVDA, AMD, META, AMZN, AAPL
- **Kontostand**: $9,603.75
- **Trades heute**: 0 (keine Signale)

### Probleme identifiziert:
1. MIN_SIGNAL_STRENGTH = 60 (zu hoch)
2. ETH hat eigene Schwelle = 70 (noch höher)
3. KAINE Trades ausgeführt (Signal-Stärke zu niedrig)
4. Dashboard nicht erreichbar (502)

---

## 🎯 Optimierungs-Phasen

### Phase 1: Sofort - Signal-Schwellen senken (5 Min)
- [ ] MIN_SIGNAL_STRENGTH: 60 → **45**
- [ ] ETH_MIN_SIGNAL_STRENGTH: 70 → **50**
- [ ] ORB_ENABLED = True (schon aktiv)

### Phase 2: Risiko & Leverage (10 Min)
- [ ] Leverage anpassen:
  - Aktien: 5x → **3x** (weniger Volatilität)
  - Krypto: 2x → **3x**
- [ ] STOP_LOSS_BASE: -0.015 → **-0.02** (mehr Puffer)
- [ ] TAKE_PROFIT_BASE: 0.03 → **0.04** (mehr Gewinn)

### Phase 3: Dashboard fixen (15 Min)
- [ ] Railway Volume /app/data einbinden
- [ ] Dashboard API zum Laufen bringen
- [ ] Endpoints:
  - /api/health
  - /api/balance
  - /api/open-trades
  - /api/capital/history (NEU)

### Phase 4: Trading-Zeiten erweitern (5 Min)
- [ ] Aktien: 24/7 Trading erlauben (wie Krypto)
- [ ] ORB (Opening Range Breakout) aktivieren

### Phase 5: Monitoring & Alerts (10 Min)
- [ ] Tägliche Performance-Logs
- [ ] Capital.com History Endpoint integrieren
- [ ] Drawdown-Alerts

---

## 📈 Geplante Änderungen

### strategy.py
```python
# Ändern:
MIN_SIGNAL_STRENGTH = 45  # von 60
ETH_MIN_SIGNAL_STRENGTH = 50  # von 70
TAKE_PROFIT_BASE = 0.04  # von 0.03
STOP_LOSS_BASE = -0.02  # von -0.015
```

### trading_bot.py
```python
# Ändern:
LEVERAGE = 3  # von 5 (Aktien)
CRYPTO_LEVERAGE = 3  # von 2 (Krypto)
```

### api_server.py
- Railway Volume Support
- Capital.com History Endpoint

---

## ✅ Checkpunkte

- [ ] Dev branch gepusht
- [ ] Railway deployed
- [ ] Dashboard erreichbar
- [ ] Bot tradet (Signale > 45)
- [ ] Logs in /app/data gespeichert

---

**Start:** Heute Nacht
**Ziel:** Profitabler, aktiver Bot bis morgen früh
