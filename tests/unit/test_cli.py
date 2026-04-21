from __future__ import annotations

from pathlib import Path

import pytest
from click.testing import CliRunner

from paper2alpha.cli.main import cli

FIXTURE_PDF = Path(__file__).parents[1] / "cases" / "synthetic_factor_report.pdf"
MOCK_RESP_PATH = Path(__file__).parents[1] / "cases" / "mock_responses" / "pv_diverge_20d.json"


def test_run_command_happy_path(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(
        cli,
        [
            "run",
            str(FIXTURE_PDF),
            "--out",
            str(tmp_path),
            "--llm-mock",
            str(MOCK_RESP_PATH),
        ],
    )
    assert result.exit_code == 0, result.output
    assert (tmp_path / "card.json").exists()
    assert (tmp_path / "factor_pv_diverge_20d.py").exists()
    assert "pv_diverge_20d" in result.output


def test_run_command_pdf_missing_exits_nonzero(tmp_path: Path) -> None:
    runner = CliRunner()
    result = runner.invoke(
        cli,
        [
            "run",
            str(tmp_path / "does_not_exist.pdf"),
            "--out",
            str(tmp_path / "out"),
            "--llm-mock",
            str(MOCK_RESP_PATH),
        ],
    )
    assert result.exit_code != 0


def test_version_flag() -> None:
    runner = CliRunner()
    result = runner.invoke(cli, ["--version"])
    assert result.exit_code == 0
    assert "paper2alpha" in result.output.lower() or "0.1.0" in result.output


def test_run_command_missing_api_key_prints_clean_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # Clear env so load_config raises
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    runner = CliRunner()
    result = runner.invoke(
        cli,
        [
            "run",
            str(FIXTURE_PDF),
            "--out",
            str(tmp_path),
            # Note: no --llm-mock, so the config path is taken
        ],
    )
    assert result.exit_code != 0
    # Clean message, not a traceback
    assert "Error:" in result.output
    assert "API key missing" in result.output
    # Specifically NOT a Python traceback
    assert "Traceback" not in result.output
