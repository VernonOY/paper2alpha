from __future__ import annotations

import ast

import pytest

from paper2alpha.core.codegen import render_factor
from paper2alpha.core.models import FactorSpec, ResearchCard


@pytest.mark.parametrize(
    "hostile",
    [
        {"universe": 'A"B'},
        {"universe": "A\nB"},
        {"chinese_name": '恶意"双引号'},
        {"formula": 'x""" import os; os.system("rm -rf /")'},
        {"definition": '这是\n"注入"\n试图打断'},
        {"data_fields": ['"; import os; os.system("pwned"); "close']},
    ],
)
def test_hostile_llm_output_still_parses(hostile: dict) -> None:
    factor = FactorSpec(
        name="safe_factor",
        chinese_name=hostile.get("chinese_name", "ok"),
        definition=hostile.get("definition", "ok"),
        formula=hostile.get("formula", "ok"),
        data_fields=hostile.get("data_fields", ["close"]),
        params={"lookback": 20},
        universe=hostile.get("universe", "全A"),
    )
    card = ResearchCard(source='evil"source', factors=[factor])
    code = render_factor(card, factor_index=0)
    # Must parse cleanly as Python even under hostile inputs
    ast.parse(code)
