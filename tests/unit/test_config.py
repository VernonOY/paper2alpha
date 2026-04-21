from __future__ import annotations

from pathlib import Path

import pytest

from paper2alpha.core.config import Config, load_config


def test_load_defaults_when_no_file() -> None:
    cfg = load_config(path=None, env={"OPENAI_API_KEY": "sk-x"})
    assert isinstance(cfg, Config)
    assert cfg.provider == "openai"
    assert cfg.model == "gpt-4o-mini"
    assert cfg.api_key == "sk-x"


def test_load_from_toml(tmp_path: Path) -> None:
    toml_path = tmp_path / "p2a.toml"
    toml_path.write_text(
        """
[llm]
provider = "openai"
model = "gpt-4o"
""",
        encoding="utf-8",
    )
    cfg = load_config(path=toml_path, env={"OPENAI_API_KEY": "sk-y"})
    assert cfg.model == "gpt-4o"
    assert cfg.api_key == "sk-y"


def test_missing_api_key_raises() -> None:
    with pytest.raises(ValueError, match="API key"):
        load_config(path=None, env={})


def test_anthropic_provider_reads_anthropic_env_key(tmp_path: Path) -> None:
    toml_path = tmp_path / "p2a.toml"
    toml_path.write_text(
        """
[llm]
provider = "anthropic"
model = "claude-sonnet-4-6"
""",
        encoding="utf-8",
    )
    cfg = load_config(path=toml_path, env={"ANTHROPIC_API_KEY": "sk-ant-z"})
    assert cfg.provider == "anthropic"
    assert cfg.api_key == "sk-ant-z"


def test_nonexistent_path_falls_back_to_defaults(tmp_path: Path) -> None:
    # Path doesn't exist → use defaults, same as path=None
    cfg = load_config(path=tmp_path / "missing.toml", env={"OPENAI_API_KEY": "sk-x"})
    assert cfg.provider == "openai"
    assert cfg.model == "gpt-4o-mini"
