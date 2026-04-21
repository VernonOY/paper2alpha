from __future__ import annotations

import subprocess
import sys
from pathlib import Path

FIXTURE_PDF = Path(__file__).parents[1] / "cases" / "synthetic_factor_report.pdf"
MOCK_RESP = Path(__file__).parents[1] / "cases" / "mock_responses" / "pv_diverge_20d.json"


def test_p2a_run_cli_end_to_end(tmp_path: Path) -> None:
    """Invoke ``python -m paper2alpha.cli.main run ...`` as a real subprocess.

    This exercises the actual packaging + entry-point wiring + ``__main__`` guard,
    catching import/packaging errors that ``CliRunner`` unit tests would miss.
    """
    cmd = [
        sys.executable,
        "-m",
        "paper2alpha.cli.main",
        "run",
        str(FIXTURE_PDF),
        "--out",
        str(tmp_path),
        "--llm-mock",
        str(MOCK_RESP),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    assert proc.returncode == 0, proc.stderr
    assert "pv_diverge_20d" in proc.stdout
    assert (tmp_path / "card.json").exists()
    assert (tmp_path / "factor_pv_diverge_20d.py").exists()
    assert (tmp_path / "qtype_report.json").exists()
