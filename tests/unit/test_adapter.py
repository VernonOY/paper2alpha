from __future__ import annotations

from datetime import date
from typing import cast

from paper2alpha.core.adapter import DataAdapter


class DummyAdapter:
    def get_price(
        self, field: str, start: date, end: date, universe: str
    ) -> dict[str, list[float]]:
        return {"000001.SZ": [1.0, 1.1, 1.2]}

    def get_trading_days(self, start: date, end: date) -> list[date]:
        return [date(2024, 1, d) for d in (2, 3, 4)]


def test_dummy_satisfies_protocol_at_runtime() -> None:
    adapter: DataAdapter = cast(DataAdapter, DummyAdapter())
    px = adapter.get_price("close", date(2024, 1, 1), date(2024, 1, 31), "全A")
    assert "000001.SZ" in px


def test_missing_method_fails_isinstance() -> None:
    class Incomplete:
        def get_price(
            self, field: str, start: date, end: date, universe: str
        ) -> dict[str, list[float]]:
            return {}

    assert not isinstance(Incomplete(), DataAdapter)


def test_complete_class_passes_isinstance() -> None:
    assert isinstance(DummyAdapter(), DataAdapter)
