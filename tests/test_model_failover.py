import asyncio
from unittest.mock import AsyncMock, MagicMock
import pytest
from backend.llm.client import AIClient
from backend.config import config


@pytest.mark.parametrize("structured", [True, False])
def test_unavailable_model(monkeypatch, structured):
    monkeypatch.setattr(config, "llm_model", "primary")
    monkeypatch.setattr(config, "llm_fallback_models", ["primary", "second"])
    client = MagicMock()
    create = AsyncMock(side_effect=[RuntimeError("404 model not found"), "result"])
    client.chat.completions.create = create
    assert asyncio.run(AIClient()._complete(client, structured=structured)) == "result"
    assert [call.kwargs["model"] for call in create.await_args_list] == ["primary", "second"]
