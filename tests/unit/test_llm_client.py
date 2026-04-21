from __future__ import annotations

import pytest

from paper2alpha.core.llm_client import LLMClient, MockClient


def test_mock_client_returns_registered_response() -> None:
    client: LLMClient = MockClient({"hello": '{"ok": true}'})
    out = client.complete_json(system="s", user="hello")
    assert out == '{"ok": true}'


def test_mock_client_unregistered_key_raises() -> None:
    client = MockClient({})
    with pytest.raises(KeyError):
        client.complete_json(system="s", user="unknown")


def test_mock_client_records_last_call() -> None:
    client = MockClient({"k": "{}"})
    client.complete_json(system="sys", user="k")
    assert client.last_call == {"system": "sys", "user": "k"}


def test_mock_client_contains_match() -> None:
    client = MockClient({"needle": '{"x": 1}'}, match="contains")
    out = client.complete_json(system="s", user="a big haystack with needle inside")
    assert out == '{"x": 1}'


def test_mock_client_contains_no_match_raises() -> None:
    client = MockClient({"needle": "{}"}, match="contains")
    with pytest.raises(KeyError):
        client.complete_json(system="s", user="no relevant keyword")
