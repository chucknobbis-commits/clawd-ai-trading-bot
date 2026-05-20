# AI Crypto Trading Bot Plan

## Objective
Build a Python-based AI-powered crypto trading bot that discovers, backtests, and retains only the highest-performing high-risk strategies. The system must incorporate both conventional technical methods and experimental esoteric signals such as crypto natal charts, astrology, moon cycles, and alternative timing theories.

## Scope
- Python-first implementation
- Strategy research and discovery
- Backtesting with walk-forward validation
- Esoteric signal integration
- Ranking and filtering of only top-performing strategies
- Support for minimal-KYC execution paths
- Paper trading before any live execution

## Phase 1: Research and Strategy Discovery
1. Launch the research agent(s): `crypto-researcher` and `strategy-tester`.
2. Collect and rank known strategy families:
   - Trend-following, mean reversion, breakout, momentum, volatility, market-making
   - AI-assisted signal generation and ensemble meta-strategies
   - On-chain and sentiment signals for crypto-specific advantage
   - Astrology and cycle-based timing indicators
3. Document high-confidence signals and data sources.
4. Produce a candidate strategy catalog with parameter ranges.

## Phase 2: Backtesting Engine
1. Build a modular Python backtester.
2. Create a strategy interface for clean plug-and-play testing.
3. Implement metrics for high-risk selection:
   - CAGR, Sharpe ratio, win rate, max drawdown, profit factor
   - High risk multipliers and scaled position sizing
   - Stability across multiple market regimes
4. Add walk-forward validation and out-of-sample testing.

## Phase 3: Esoteric Signal Integration
1. Add astrology-based features:
   - lunar phase, moon cycles, zodiac transitions, planetary aspects
   - token launch charts and time-based natal signals when available
2. Add crypto-native alternative signals:
   - token supply unlock schedules, whale flows, liquidity changes, miner/validator activity
   - social sentiment, news momentum, and forum buzz
3. Combine these with technical indicators in candidate strategies.

## Phase 4: Strategy Filtering and Selection
1. Execute large-scale candidate sweeps.
2. Keep only strategies that meet top-tier performance thresholds.
3. Rank strategies by a composite high-risk score.
4. Store the surviving strategy signatures and their winning parameters.

## Phase 5: Execution Architecture
1. Design an execution adapter layer.
2. Prioritize wallet-first, DEX execution on chains with low onboarding friction.
3. Add low-KYC CEX adapters as secondary execution venues.
4. Keep execution simple, auditable, and optional until paper-trading is validated.

## Phase 6: Monitoring and Continuous Adaptation
1. Create a live monitoring pipeline and trade audit logs.
2. Add performance drift detection and strategy rotation.
3. Automate retraining and candidate refresh from research output.

## Platform Compatibility
- Primary: DEX / wallet-based swaps on Ethereum-compatible chains
- Secondary: low-KYC CEX APIs (Pionex, KuCoin, OKX, Bybit) where permitted
- Implementation must be modular so exchange adapters can be added later

## Deliverables
- `agents/crypto-researcher.md`
- `agents/strategy-tester.md`
- Python backtesting package under `trading_bot/`
- Strategy research catalog under `research/`
- `README.md` with setup and next steps
- High-risk backtest ranking report workflow

## Notes
- Respect jurisdictional compliance. Minimal KYC is an execution preference, not a recommendation to evade regulation.
- Start with paper trading and backtesting; do not deploy live trading until the strategy engine is validated.
