from __future__ import annotations

from pathlib import Path

import pytest

from paper2alpha.core.pdf_parser import ParsedPDF, parse_pdf

FIXTURE = Path(__file__).parents[1] / "cases" / "synthetic_factor_report.pdf"


def test_parse_returns_text_and_sections() -> None:
    parsed = parse_pdf(FIXTURE)
    assert isinstance(parsed, ParsedPDF)
    assert "pv_diverge_20d" in parsed.full_text
    assert len(parsed.sections) >= 2
    assert any("因子定义" in s.heading for s in parsed.sections)


def test_parse_missing_file_raises() -> None:
    with pytest.raises(FileNotFoundError):
        parse_pdf(Path("/does/not/exist.pdf"))


def test_parsed_pdf_has_nonempty_pages() -> None:
    parsed = parse_pdf(FIXTURE)
    assert parsed.num_pages >= 1
    assert parsed.pages[0].strip()
