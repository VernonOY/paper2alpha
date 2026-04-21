from __future__ import annotations

import ast

import pytest

from paper2alpha.core.codegen import CodegenError, render_factor
from paper2alpha.core.models import FactorSpec, ReportedMetrics, ResearchCard


def _card() -> ResearchCard:
    return ResearchCard(
        source="S",
        factors=[
            FactorSpec(
                name="pv_diverge_20d",
                chinese_name="20日量价背离",
                definition="def",
                formula="-corr(...)",
                data_fields=["close", "volume"],
                params={"lookback": 20},
                universe="全A",
                reported_metrics=ReportedMetrics(ic_mean=0.04, backtest_period="2020~2023"),
            )
        ],
    )


def test_render_produces_parseable_python() -> None:
    code = render_factor(_card(), factor_index=0)
    ast.parse(code)  # must be syntactically valid


def test_render_includes_factor_name_constant() -> None:
    code = render_factor(_card(), factor_index=0)
    assert 'FACTOR_NAME = "pv_diverge_20d"' in code


def test_render_includes_lookback_from_params() -> None:
    code = render_factor(_card(), factor_index=0)
    assert "LOOKBACK = 20" in code


def test_render_includes_data_fields_list_literal() -> None:
    code = render_factor(_card(), factor_index=0)
    assert '["close", "volume"]' in code


def test_render_out_of_range_index_raises() -> None:
    with pytest.raises(CodegenError):
        render_factor(_card(), factor_index=5)


def test_render_negative_index_raises() -> None:
    with pytest.raises(CodegenError):
        render_factor(_card(), factor_index=-1)
