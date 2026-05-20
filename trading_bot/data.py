from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd

from .esoteric import AstroFeatureGenerator


@dataclass
class DataPreparation:
    data_path: Path

    def load_ohlcv_csv(self) -> pd.DataFrame:
        df = pd.read_csv(self.data_path, parse_dates=["timestamp"])
        required = {"timestamp", "open", "high", "low", "close", "volume"}
        if not required.issubset(df.columns):
            raise ValueError(f"CSV must include columns: {required}")
        df = df.sort_values("timestamp").reset_index(drop=True)
        return df

    def add_technical_indicators(self, df: pd.DataFrame, params: Dict[str, int] | None = None) -> pd.DataFrame:
        params = params or {"fast_window": 9, "slow_window": 21, "rsi_period": 14}
        result = df.copy()
        result["sma_fast"] = result["close"].rolling(window=params["fast_window"], min_periods=1).mean()
        result["sma_slow"] = result["close"].rolling(window=params["slow_window"], min_periods=1).mean()
        result["rsi"] = self._compute_rsi(result["close"], params["rsi_period"])
        result["atr"] = self._compute_atr(result)
        return result

    def add_esoteric_features(self, df: pd.DataFrame, token_launch_date: str | None = None) -> pd.DataFrame:
        result = AstroFeatureGenerator.add_moon_cycle_features(df, date_column="timestamp")
        if token_launch_date:
            launch_date = pd.to_datetime(token_launch_date).to_pydatetime()
            result = AstroFeatureGenerator.add_crypto_natal_features(result, launch_date, date_column="timestamp")
        result = AstroFeatureGenerator.add_zodiac_transition_feature(result, date_column="timestamp")
        return result

    def prepare(self, token_launch_date: str | None = None) -> pd.DataFrame:
        df = self.load_ohlcv_csv()
        df = self.add_technical_indicators(df)
        df = self.add_esoteric_features(df, token_launch_date=token_launch_date)
        return df

    @staticmethod
    def _compute_rsi(close: pd.Series, period: int = 14) -> pd.Series:
        delta = close.diff().fillna(0)
        gain = delta.clip(lower=0)
        loss = -delta.clip(upper=0)
        avg_gain = gain.rolling(window=period, min_periods=period).mean()
        avg_loss = loss.rolling(window=period, min_periods=period).mean()
        rs = avg_gain / avg_loss.replace(0, np.nan)
        rsi = 100 - (100 / (1 + rs))
        return rsi.fillna(50)

    @staticmethod
    def _compute_atr(df: pd.DataFrame, period: int = 14) -> pd.Series:
        high_low = df["high"] - df["low"]
        high_close = (df["high"] - df["close"].shift(1)).abs()
        low_close = (df["low"] - df["close"].shift(1)).abs()
        tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
        return tr.rolling(window=period, min_periods=1).mean()
