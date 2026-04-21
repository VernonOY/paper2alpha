from __future__ import annotations

import json
from pathlib import Path

import pytest

from paper2alpha.core.extractor import Extractor, ExtractorError
from paper2alpha.core.llm_client import MockClient
from paper2alpha.core.pdf_parser import parse_pdf

FIXTURE_PDF = Path(__file__).parents[1] / "cases" / "synthetic_factor_report.pdf"
MOCK_RESP = (
    Path(__file__).parents[1] / "cases" / "mock_responses" / "pv_diverge_20d.json"
).read_text(encoding="utf-8")


def test_extract_returns_valid_research_card() -> None:
    client = MockClient({"pv_diverge_20d": MOCK_RESP}, match="contains")
    extractor = Extractor(llm=client)
    parsed = parse_pdf(FIXTURE_PDF)
    card = extractor.extract(parsed)
    assert card.factors[0].name == "pv_diverge_20d"
    assert card.factors[0].reported_metrics is not None


def test_extract_rejects_malformed_json() -> None:
    client = MockClient({"pv_diverge_20d": "{ not json"}, match="contains")
    extractor = Extractor(llm=client)
    parsed = parse_pdf(FIXTURE_PDF)
    with pytest.raises(ExtractorError, match="invalid JSON"):
        extractor.extract(parsed)


def test_extract_rejects_schema_mismatch() -> None:
    client = MockClient({"pv_diverge_20d": json.dumps({"source": "x"})}, match="contains")
    extractor = Extractor(llm=client)
    parsed = parse_pdf(FIXTURE_PDF)
    with pytest.raises(ExtractorError, match="schema"):
        extractor.extract(parsed)
