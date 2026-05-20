from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Iterable, List

import numpy as np
import pandas as pd

from .strategy import BaseStrategy, StrategyResult


@dataclass
class BacktestResult:
    strategy: BaseStrategy
    metrics: StrategyResult
    equity_curve: pd.Series


class Backtester:
    def __init__(self, market_data: pd.DataFrame):
        self.market_data = market_data.copy()

    def run(self, strategy: BaseStrategy) -> BacktestResult:
        strategy.validate(self.market_data)
        signals = strategy.generate_signals(self.market_data).shift(1).fillna(0)
        returns = self.market_data["close"].pct_change().fillna(0)
        position = signals.clip(-1, 1)
        pnl = position * returns
        equity = (1 + pnl).cumprod()

        metrics = self._compute_metrics(pnl, equity)
        return BacktestResult(strategy=strategy, metrics=metrics, equity_curve=equity)

    def _compute_metrics(self, pnl: pd.Series, equity: pd.Series) -> StrategyResult:
        gross_profit = pnl[pnl > 0].sum()
        gross_loss = -pnl[pnl < 0].sum()
        win_rate = float((pnl > 0).sum() / max(1, len(pnl.dropna())))
        sharpe = float(np.sqrt(252) * pnl.mean() / max(1e-9, pnl.std()))
        max_drawdown = float(self._max_drawdown(equity))
        profit_factor = float(gross_profit / max(1e-9, gross_loss))
        total_return = float(equity.iloc[-1] - 1.0)
        return StrategyResult(
            name=strategy.name,
            returns=total_return,
            win_rate=win_rate,
            sharpe=sharpe,
            max_drawdown=max_drawdown,
            profit_factor=profit_factor,
            trades=int((signals.diff().fillna(0) != 0).sum()),
            metadata={"gross_profit": gross_profit, "gross_loss": gross_loss},
        )

    def rank_strategies(self, strategies: Iterable[BaseStrategy], top_n: int = 5) -> List[BacktestResult]:
        results = [self.run(strategy) for strategy in strategies]
        sorted_results = sorted(results, key=lambda result: self._selection_score(result.metrics), reverse=True)
        return sorted_results[:top_n]

    @staticmethod
    def _selection_score(metrics: StrategyResult) -> float:
        risk_penalty = max(0.0, metrics.max_drawdown)
        return metrics.returns * 2 + metrics.sharpe * 5 + metrics.win_rate * 10 - risk_penalty * 8

    @staticmethod
    def _max_drawdown(equity: pd.Series) -> float:
        rolling_max = equity.cummax()
        drawdown = (equity - rolling_max) / rolling_max
        return float(drawdown.min())
