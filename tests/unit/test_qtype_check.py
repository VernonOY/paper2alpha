from __future__ import annotations

from paper2alpha.core.qtype_check import CheckReport, check_code

CLEAN_CODE = """from __future__ import annotations

X = 1
"""

# Minimal look-ahead snippet that trips qtype's QT001 rule (shift(-1) with negative int)
DIRTY_CODE = """import pandas as pd

def f(df: pd.DataFrame) -> pd.Series:
    return df["close"].shift(-1)
"""


def test_check_clean_code_passes() -> None:
    report = check_code(CLEAN_CODE)
    assert isinstance(report, CheckReport)
    assert report.passed
    assert report.violations == []


def test_check_dirty_code_reports_violations() -> None:
    report = check_code(DIRTY_CODE)
    assert not report.passed
    assert len(report.violations) >= 1
    # Violation dict shape
    v = report.violations[0]
    assert set(v.keys()) >= {"rule", "severity", "message", "line"}
    assert v["rule"].startswith("QT")
    assert v["severity"] == "error"


def test_check_syntax_error_reports_qt000() -> None:
    # syntax errors are surfaced as a single QT000 violation by qtype
    report = check_code("def broken( :")
    assert not report.passed
    assert any(v["rule"] == "QT000" for v in report.violations)
