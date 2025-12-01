from abc import ABC, abstractmethod
from decimal import Decimal
from typing import Any


class ExchangeClient(ABC):
    @abstractmethod
    async def __aenter__(self):
        return self

    @abstractmethod
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        pass

    @abstractmethod
    async def get_current_price(self, symbol: str) -> Decimal:
        pass

    @abstractmethod
    async def get_ticker(self, symbol: str) -> dict[str, Any]:
        pass

    @abstractmethod
    async def get_klines(
        self, symbol: str, interval: str, limit: int = 100
    ) -> list[dict[str, Any]]:
        pass

    @abstractmethod
    async def get_orderbook(self, symbol: str, depth: int = 20) -> dict[str, Any]:
        pass

    @abstractmethod
    async def get_recent_trades(self, symbol: str, limit: int = 500) -> list[dict[str, Any]]:
        pass

    @abstractmethod
    async def get_open_interest(
        self, symbol: str, interval: str, limit: int = 100
    ) -> list[dict[str, Any]]:
        pass

    @abstractmethod
    async def get_funding_rate(self, symbol: str) -> dict[str, Any]:
        pass

    @abstractmethod
    async def get_long_short_ratio(
        self, symbol: str, interval: str, limit: int = 100
    ) -> list[dict[str, Any]]:
        pass
