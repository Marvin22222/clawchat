# Backtesting System für ApiBot

Ein einfaches aber akkurates Backtesting-System für den Trading Bot.

## 📁 Struktur

```
backtest/
├── __init__.py      # Package exports
├── data_loader.py   # Daten laden (yfinance + CCXT)
├── strategy_adapter.py  # Strategy Wrapper
├── costs.py         # Trading-Kosten (Commission + Slippage)
├── engine.py        # Backtesting Engine
└── README.md       # Diese Datei
```

## 🚀 Schnellstart

```python
from backtest import run_backtest, load_stock_data, BacktestStrategy, CostPresets

# 1. Daten laden (Aktien)
df = load_stock_data('AAPL', period='2y', interval='1d')

# 2. Backtest ausführen
results = run_backtest(
    df=df,
    initial_capital=10000,
    position_size_pct=0.1,  # 10% pro Trade
    verbose=True
)
```

## 📊 Unterstützte Assets

### Aktien (yfinance)
```python
from backtest import load_stock_data

# Einzelne Aktie
df = load_stock_data('AAPL', period='1y')

# Mehrere Aktien
from backtest import load_multiple_stocks
data = load_multiple_stocks(['AAPL', 'TSLA', 'NVDA'], period='1y')
```

### Krypto (CCXT)
```python
from backtest import load_crypto_data

# Einzelnes Paar
df = load_crypto_data('BTC/USDT', exchange='binance', timeframe='1h')

# Mehrere Paare
from backtest import load_multiple_crypto
data = load_multiple_crypto(['BTC/USDT', 'ETH/USDT'], days_back=30)
```

## ⚙️ Kosten-Modell

```python
from backtest import CostPresets, CostCalculator

# Voreinstellungen
stocks = CostPresets.stocks()     # 0.1% Commission + 0.05% Slippage
cfd = CostPresets.cfd()           # 0.2% + 0.1% mit 5x Leverage
crypto_spot = CostPresets.crypto_spot()
crypto_futures = CostPresets.crypto_futures()

# Oder eigene Einstellungen
custom = CostCalculator(
    commission=0.001,    # 0.1%
    slippage_pct=0.0005, # 0.05%
    leverage=1.0
)
```

## 📈 Backtest ausführen

```python
from backtest import (
    run_backtest,
    load_stock_data,
    BacktestStrategy,
    CostPresets
)

# Daten laden
df = load_stock_data('TSLA', period='2y', interval='1d')
df.name = 'TSLA'

# Strategy & Costs
strategy = BacktestStrategy(name="MACD_RSI")
costs = CostPresets.stocks()

# Backtest
results = run_backtest(
    df=df,
    strategy=strategy,
    cost_calculator=costs,
    initial_capital=10000,
    position_size_pct=0.1,
    verbose=True
)

# Ergebnisse
print(results['total_return_pct'])  # -0.72%
print(results['metrics']['sharpe_ratio'])  # -0.24
```

## 📋 Metriken

Der Backtest berechnet folgende Metriken:

| Metrik | Beschreibung |
|--------|--------------|
| `total_return_pct` | Gesamtrendite |
| `annual_return_pct` | Annualisierte Rendite |
| `sharpe_ratio` | Sharpe Ratio (risk-adjusted) |
| `max_drawdown_pct` | Maximaler Drawdown |
| `win_rate` | Gewinnrate |
| `profit_factor` | Profit Factor |
| `avg_win` | Durchschnittlicher Gewinn |
| `avg_loss` | Durchschnittlicher Verlust |

## 🔧 CLI Nutzung

```bash
# Daten-Test
python backtest/data_loader.py

# Kosten-Test
python backtest/costs.py

# Strategy-Test
python backtest/strategy_adapter.py

# Full Backtest
python backtest/engine.py
```

## 📝 Lizenz

MIT License
