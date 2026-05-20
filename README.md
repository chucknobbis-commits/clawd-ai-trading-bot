# AI Crypto Trading Bot

This repository is the foundation for a Python-based AI crypto trading bot focused on high-risk, high-win-rate strategies. It combines traditional technical trading, crypto-native signals, and esoteric methods such as astrology and lunar cycle timing.

## What is included
- Planning and research artifacts
- Agent definitions for research and strategy testing
- A modular Python trading bot skeleton
- Backtesting and strategy ranking framework

## Getting Started
1. Create a Python virtual environment:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the backtest CLI:
   ```bash
   python -m trading_bot.cli backtest --data data/sample_ohlcv.csv --top 5
   ```

## Next Steps
- Populate `research/strategy_catalog.md` with candidate strategies.
- Add real historical OHLCV data under `data/`.
- Implement exchange connectors for paper trading.
- Build the strategy generation engine to discover and validate new signals.
