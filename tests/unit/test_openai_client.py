from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import pytest

from paper2alpha.core.llm_client import OpenAIClient


@patch("openai.OpenAI")
def test_openai_client_returns_content(mock_openai_cls: MagicMock) -> None:
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content='{"ok": true}'))]
    )
    mock_openai_cls.return_value = mock_client

    client = OpenAIClient(api_key="sk-test", model="gpt-4o-mini")
    out = client.complete_json(system="sys", user="usr")

    assert out == '{"ok": true}'
    mock_client.chat.completions.create.assert_called_once()
    call_kwargs = mock_client.chat.completions.create.call_args.kwargs
    assert call_kwargs["model"] == "gpt-4o-mini"
    assert call_kwargs["response_format"] == {"type": "json_object"}
    assert call_kwargs["messages"][0]["role"] == "system"
    assert call_kwargs["messages"][1]["role"] == "user"


@patch("openai.OpenAI")
def test_openai_client_raises_on_empty_content(mock_openai_cls: MagicMock) -> None:
    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = SimpleNamespace(
        choices=[SimpleNamespace(message=SimpleNamespace(content=None))]
    )
    mock_openai_cls.return_value = mock_client

    client = OpenAIClient(api_key="sk-test")
    with pytest.raises(RuntimeError, match="empty content"):
        client.complete_json(system="s", user="u")
