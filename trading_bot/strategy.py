from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Dict, List

import pandas as pd


@dataclass
class StrategyResult:
    name: str
    returns: float
    win_rate: float
    sharpe: float
    max_drawdown: float
    profit_factor: float
    trades: int
    metadata: Dict[str, float]


class BaseStrategy(ABC):
    name: str = "base"

    def __init__(self, parameters: Dict[str, float] | None = None):
        self.parameters = parameters or {}

    @abstractmethod
    def generate_signals(self, market_data: pd.DataFrame) -> pd.Series:
        """Return a signal series: 1 for long, -1 for short, 0 for neutral."""
        raise NotImplementedError

    def validate(self, market_data: pd.DataFrame) -> None:
        if not {"open", "high", "low", "close", "volume"}.issubset(market_data.columns):
            raise ValueError("Market data must include open, high, low, close, and volume columns.")


class MovingAverageCrossoverStrategy(BaseStrategy):
    name = "moving_average_crossover"

    def generate_signals(self, market_data: pd.DataFrame) -> pd.Series:
        self.validate(market_data)
        fast = int(self.parameters.get("fast_window", 9))
        slow = int(self.parameters.get("slow_window", 21))
        close = market_data["close"]
        fast_ma = close.rolling(window=fast, min_periods=1).mean()
        slow_ma = close.rolling(window=slow, min_periods=1).mean()
        signals = pd.Series(0, index=close.index)
        signals[fast_ma > slow_ma] = 1
        signals[fast_ma < slow_ma] = -1
        return signals


class MoonCycleTimingStrategy(BaseStrategy):
    name = "moon_cycle_timing"

    def generate_signals(self, market_data: pd.DataFrame) -> pd.Series:
        self.validate(market_data)
        moon_phase = market_data.get("moon_phase")
        if moon_phase is None:
            raise ValueError("Market data must include moon_phase for MoonCycleTimingStrategy.")

        signals = pd.Series(0, index=market_data.index)
        # Favor long positions on waxing moon phases, short on waning.
        signals[moon_phase.between(0.0, 0.5)] = 1
        signals[moon_phase.between(0.5, 1.0)] = -1
        return signals


class StrategyRegistry:
    _registry: Dict[str, type[BaseStrategy]] = {
        MovingAverageCrossoverStrategy.name: MovingAverageCrossoverStrategy,
        MoonCycleTimingStrategy.name: MoonCycleTimingStrategy,
    }

    @classmethod
    def create(cls, name: str, parameters: Dict[str, float] | None = None) -> BaseStrategy:
        if name not in cls._registry:
            raise KeyError(f"Unknown strategy: {name}")
        return cls._registry[name](parameters)

    @classmethod
    def list_strategies(cls) -> List[str]:
        return list(cls._registry.keys())
