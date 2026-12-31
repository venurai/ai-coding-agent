from types import SimpleNamespace

import pytest

import src.services.llm_service as llm_service


def test_get_llm_creates_chat_openai(monkeypatch):

    fake_settings = SimpleNamespace(
        openai_api_key="test-api-key",
        openai_model="test-model",
    )

    monkeypatch.setattr(
        llm_service,
        "get_settings",
        lambda: fake_settings,
    )

    captured = {}

    class FakeChatOpenAI:

        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(
        llm_service,
        "ChatOpenAI",
        FakeChatOpenAI,
    )

    llm_service.get_llm.cache_clear()

    try:
        llm_service.get_llm()

        assert captured["model"] == "test-model"
        assert captured["api_key"] == "test-api-key"

    finally:
        llm_service.get_llm.cache_clear()


def test_get_llm_fails_without_api_key(monkeypatch):

    fake_settings = SimpleNamespace(
        openai_api_key=None,
        openai_model="test-model",
    )

    monkeypatch.setattr(
        llm_service,
        "get_settings",
        lambda: fake_settings,
    )

    llm_service.get_llm.cache_clear()

    try:
        with pytest.raises(ValueError, match="OPENAI_API_KEY is missing"):
            llm_service.get_llm()

    finally:
        llm_service.get_llm.cache_clear()


def test_get_llm_reuses_cached_instance(monkeypatch):

    fake_settings = SimpleNamespace(
        openai_api_key="test-api-key",
        openai_model="test-model",
    )

    monkeypatch.setattr(
        llm_service,
        "get_settings",
        lambda: fake_settings,
    )

    instances = []

    class FakeChatOpenAI:

        def __init__(self, **kwargs):
            instances.append(self)

    monkeypatch.setattr(
        llm_service,
        "ChatOpenAI",
        FakeChatOpenAI,
    )

    llm_service.get_llm.cache_clear()

    try:
        first = llm_service.get_llm()
        second = llm_service.get_llm()

        assert first is second
        assert len(instances) == 1

    finally:
        llm_service.get_llm.cache_clear()