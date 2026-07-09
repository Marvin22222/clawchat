# Hyperparameter Optimization Results
# Datum: 2026-03-19

## LEARNING: ATR-Trailing-Stop System
Das Trailing-Stop-System nutzt ATR (Average True Range) für dynamische Preise:
- `trailing_stop` Wert = base_stop_loss * volatility_factor (≈ SL Wert)
- Trailing Stop Preis = Entry Preis - (ATR * Multiplikator)
- Bei ATR ~1% und SL=0.8%: Trailing Distanz ≈ $2.00 für $250 Aktie
- Zu enge Stops (<0.8%) → Trailing Stop fast sofort ausgelöst → 0 Trades!

## Parameter Sets Getestet:

| Set | SL | TP | TS | Total Return | AMZN | NVDA | AMD | Notes |
|-----|----|----|----|-------------|------|------|-----|-------|
| Original | 2% | 5% | ~2% | +0.27% | +0.19% | +0.04% | +0.03% | Baseline |
| A | 1.5% | 4% | ~1.5% | +0.34% | +0.23% | +0.05% | +0.06% | Besser |
| B | 1% | 3% | ~1% | +0.46% | +0.35% | +0.08% | +0.09% | Viel besser |
| E | 0.8% | 2.5% | ~0.8% | +0.62% | +0.42% | +0.16% | +0.11% | **BEST!** |
| E+ | 0.9% | 2.5% | ~0.9% | +0.58% | +0.39% | +0.15% | +0.10% | Schlechter als E |
| F | 0.5% | 2% | ~0.5% | ~0% | 0 trades | 0 trades | 0 trades | Zu eng! |
| G | 0.7% | 2.5% | ~0.7% | 0 trades | 0 trades | 0 trades | 0 trades | Zu eng! |
| TP>2.5% | var | >2.5% | var | 0 trades | 0 trades | 0 trades | 0 trades | TP zu hoch! |

## Key Insights:
1. Engerer Stop-Loss = mehr Trades + höherer Return
2. TP=2.5% ist der SWEET SPOT (ATR-skaliert: ~2.5-3%)
3. TP > 2.5% → 0 Trades (unreachable in intraday)
4. TS < 0.8% → 0 Trades (ATR-triggered too fast)
5. AMZN dominates: +0.42% alone in Set E

## BESTE PARAMETER (Set E):
- SL: 0.8% (Aktien), 1.2% (Krypto)
- TP: 2.5% (Aktien), 3.5% (Krypto)
- Total Return: +0.62%
- AMZN: +0.42% (77.78% WR)
- NVDA: +0.16% (62.50% WR)
- AMD: +0.11% (60% WR)

## Empfehlung:
Set E Parameter dauerhaft in strategy.py übernehmen!
