# ApiBot - Trading Bot Projekt

## Status (2026-04-03)

### Backtest Ergebnisse (500 Trials, 30 Tage)
- **Total PnL:** +$607.72
- **Avg Return:** +6.08%

| Asset | Return | Win Rate | Trades |
|-------|--------|----------|--------|
| AMD | +30.50% | 22.7% | 44 |
| TSLA | +9.26% | 100% | 2 |
| NVDA | +4.91% | 66.7% | 3 |
| META | +4.61% | 66.7% | 3 |
| ETHUSD | +1.10% | 61.0% | 41 |
| BTCUSD | +0.49% | 53.3% | 15 |
| AMZN | -0.38% | 62.5% | 8 |
| AAPL | -1.87% | 60.0% | 5 |

### Per-Asset Parameter
In strategy.py implementiert (BEST_PARAMS Dict)

### Files
- backtest_fast.py - Fast backtester mit chunking
- best_params_500trials_30days.json - Alle Ergebnisse
- strategy.py - Live Bot Strategie mit per-asset params

### GitHub
- Repo: Marvin22222/ApiBot
- PR #33: Per-asset parameters (wartet auf Marvin's Merge)
- Branch: dev → main

## Nächste Schritte
1. Marvin merged PR #33
2. Railway Deployment
3. Live Performance Monitoring
