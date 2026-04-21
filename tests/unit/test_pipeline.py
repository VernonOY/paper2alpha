from __future__ import annotations

import json
from pathlib import Path

from paper2alpha.core.llm_client import MockClient
from paper2alpha.core.pipeline import PipelineResult, run_pipeline

FIXTURE_PDF = Path(__file__).parents[1] / "cases" / "synthetic_factor_report.pdf"
MOCK_RESP = (
    Path(__file__).parents[1] / "cases" / "mock_responses" / "pv_diverge_20d.json"
).read_text(encoding="utf-8")


def test_pipeline_produces_card_and_code(tmp_path: Path) -> None:
    llm = MockClient({"pv_diverge_20d": MOCK_RESP}, match="contains")
    result = run_pipeline(pdf=FIXTURE_PDF, out_dir=tmp_path, llm=llm)
    assert isinstance(result, PipelineResult)
    assert (tmp_path / "card.json").exists()
    assert (tmp_path / "factor_pv_diverge_20d.py").exists()
    assert (tmp_path / "qtype_report.json").exists()
    card = json.loads((tmp_path / "card.json").read_text(encoding="utf-8"))
    assert card["factors"][0]["name"] == "pv_diverge_20d"
    assert result.check.passed


def test_pipeline_writes_parseable_python(tmp_path: Path) -> None:
    import ast

    llm = MockClient({"pv_diverge_20d": MOCK_RESP}, match="contains")
    run_pipeline(pdf=FIXTURE_PDF, out_dir=tmp_path, llm=llm)
    code_path = tmp_path / "factor_pv_diverge_20d.py"
    ast.parse(code_path.read_text(encoding="utf-8"))


def test_pipeline_qtype_report_has_passed_field(tmp_path: Path) -> None:
    llm = MockClient({"pv_diverge_20d": MOCK_RESP}, match="contains")
    run_pipeline(pdf=FIXTURE_PDF, out_dir=tmp_path, llm=llm)
    report = json.loads((tmp_path / "qtype_report.json").read_text(encoding="utf-8"))
    assert "passed" in report
    assert "violations" in report
    assert report["passed"] is True
