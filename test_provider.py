from nexora.provider import OllamaProvider


class FakeResponse:
    def raise_for_status(self):
        pass

    def json(self):
        return {"message": {"content": "Hello from a test."}}


def test_provider_posts_chat(monkeypatch):
    captured = {}

    def fake_post(url, json, timeout):
        captured.update(url=url, payload=json, timeout=timeout)
        return FakeResponse()

    monkeypatch.setattr("nexora.provider.requests.post", fake_post)
    provider = OllamaProvider("http://localhost:11434/", "test-model")
    result = provider.reply([{"role": "user", "content": "Hi"}])

    assert result == "Hello from a test."
    assert captured["url"] == "http://localhost:11434/api/chat"
    assert captured["payload"]["model"] == "test-model"
