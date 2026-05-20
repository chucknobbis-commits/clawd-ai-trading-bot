from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any, Dict


class ExchangeAdapter(ABC):
    @abstractmethod
    def connect(self, credentials: Dict[str, str]) -> None:
        raise NotImplementedError

    @abstractmethod
    def fetch_balance(self) -> Dict[str, float]:
        raise NotImplementedError

    @abstractmethod
    def create_order(self, symbol: str, side: str, amount: float, price: float | None = None) -> Dict[str, Any]:
        raise NotImplementedError

    @abstractmethod
    def fetch_open_orders(self, symbol: str | None = None) -> list[Dict[str, Any]]:
        raise NotImplementedError


class MinimalKycExchangeAdapter(ExchangeAdapter):
    supported_exchanges = ["pionex", "kucoin", "okx", "bybit"]

    def __init__(self, exchange_name: str):
        if exchange_name.lower() not in self.supported_exchanges:
            raise ValueError(f"Exchange {exchange_name} is not supported by MinimalKycExchangeAdapter.")
        self.exchange_name = exchange_name.lower()
        self.client = None

    def connect(self, credentials: Dict[str, str]) -> None:
        import ccxt

        exchange_class = getattr(ccxt, self.exchange_name)
        self.client = exchange_class({
            "apiKey": credentials.get("apiKey", ""),
            "secret": credentials.get("secret", ""),
        })

    def fetch_balance(self) -> Dict[str, float]:
        return self.client.fetch_balance()

    def create_order(self, symbol: str, side: str, amount: float, price: float | None = None) -> Dict[str, Any]:
        if price is None:
            return self.client.create_market_order(symbol, side, amount)
        return self.client.create_limit_order(symbol, side, amount, price)

    def fetch_open_orders(self, symbol: str | None = None) -> list[Dict[str, Any]]:
        return self.client.fetch_open_orders(symbol)
