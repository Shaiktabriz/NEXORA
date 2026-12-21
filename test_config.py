from nexora.config import Settings


def test_defaults(monkeypatch):
    monkeypatch.delenv("NEXORA_MODEL", raising=False)
    monkeypatch.delenv("NEXORA_OLLAMA_URL", raising=False)
    settings = Settings.from_env()
    assert settings.model == "qwen2.5:3b"
    assert settings.ollama_url == "http://localhost:11434"


def test_environment(monkeypatch):
    monkeypatch.setenv("NEXORA_MODEL", "tiny-model")
    monkeypatch.setenv("NEXORA_OLLAMA_URL", "http://127.0.0.1:11434/")
    settings = Settings.from_env()
    assert settings.model == "tiny-model"
    assert settings.ollama_url == "http://127.0.0.1:11434"
