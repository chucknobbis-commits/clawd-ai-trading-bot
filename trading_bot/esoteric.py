from __future__ import annotations

from datetime import datetime
from typing import Iterable

import numpy as np
import pandas as pd


class AstroFeatureGenerator:
    @staticmethod
    def lunar_phase(date: datetime) -> float:
        """Return a normalized lunar phase value between 0 and 1."""
        year = date.year
        month = date.month
        day = date.day
        if month < 3:
            year -= 1
            month += 12
        a = int(year / 100)
        b = 2 - a + int(a / 4)
        jd = int(365.25 * (year + 4716)) + int(30.6001 * (month + 1)) + day + b - 1524.5
        days_since_new = jd - 2451549.5
        new_moons = days_since_new / 29.53058867
        phase = new_moons - int(new_moons)
        return float(phase)

    @staticmethod
    def add_moon_phase(df: pd.DataFrame, date_column: str = "timestamp") -> pd.DataFrame:
        result = df.copy()
        result["moon_phase"] = result[date_column].apply(lambda timestamp: AstroFeatureGenerator.lunar_phase(pd.to_datetime(timestamp).to_pydatetime()))
        return result

    @staticmethod
    def add_moon_cycle_features(df: pd.DataFrame, date_column: str = "timestamp") -> pd.DataFrame:
        result = AstroFeatureGenerator.add_moon_phase(df, date_column=date_column)
        result["moon_age"] = result["moon_phase"] * 29.53
        result["is_full_moon"] = (result["moon_phase"] > 0.45) & (result["moon_phase"] < 0.55)
        result["is_new_moon"] = (result["moon_phase"] < 0.05) | (result["moon_phase"] > 0.95)
        return result

    @staticmethod
    def add_crypto_natal_features(df: pd.DataFrame, token_launch_date: datetime, date_column: str = "timestamp") -> pd.DataFrame:
        result = df.copy()
        launch_phase = AstroFeatureGenerator.lunar_phase(token_launch_date)
        result["launch_moon_phase"] = launch_phase
        result["launch_phase_alignment"] = (result["moon_phase"] - launch_phase).abs()
        return result

    @staticmethod
    def add_zodiac_transition_feature(df: pd.DataFrame, date_column: str = "timestamp") -> pd.DataFrame:
        result = df.copy()
        dates = pd.to_datetime(result[date_column])
        month = dates.dt.month
        result["zodiac_sign"] = ((month % 12) + 3) // 2
        return result
