from __future__ import annotations

import pytest
from pydantic import ValidationError

from paper2alpha.core.models import (
    FactorSpec,
    ReportedMetrics,
    ResearchCard,
)


def test_factor_spec_minimal_is_valid() -> None:
    spec = FactorSpec(
        name="pv_diverge_20d",
        chinese_name="20日量价背离",
        definition="过去20日成交量变化率与价格变化率的相关系数取负",
        formula="-corr(pct_change(volume, 20), pct_change(close, 20))",
        data_fields=["volume", "close"],
        params={"lookback": 20},
        universe="全A",
    )
    assert spec.name == "pv_diverge_20d"
    assert spec.params["lookback"] == 20


def test_factor_name_must_be_snake_case() -> None:
    with pytest.raises(ValidationError):
        FactorSpec(
            name="PVDiverge20D",  # CamelCase rejected
            chinese_name="x",
            definition="x",
            formula="x",
            data_fields=["close"],
            params={},
            universe="全A",
        )


def test_research_card_roundtrip_json() -> None:
    card = ResearchCard(
        source="华泰证券 2024-06 《量价背离因子深度研究》",
        factors=[
            FactorSpec(
                name="pv_diverge_20d",
                chinese_name="20日量价背离",
                definition="...",
                formula="-corr(pct_change(volume, 20), pct_change(close, 20))",
                data_fields=["volume", "close"],
                params={"lookback": 20},
                universe="全A",
                reported_metrics=ReportedMetrics(
                    ic_mean=0.045, icir=0.52, backtest_period="2015-01~2024-06"
                ),
            )
        ],
        methodology="Fama-MacBeth",
        data_source="Wind",
        limitations=["未考虑交易成本"],
    )
    dumped = card.model_dump_json()
    restored = ResearchCard.model_validate_json(dumped)
    assert restored.factors[0].reported_metrics is not None
    assert restored.factors[0].reported_metrics.ic_mean == pytest.approx(0.045)


def test_reported_metrics_icir_optional() -> None:
    m = ReportedMetrics(ic_mean=0.03, backtest_period="2018~2023")
    assert m.icir is None
