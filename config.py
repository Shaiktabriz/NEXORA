import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    ollama_url: str = "http://localhost:11434"
    model: str = "qwen2.5:3b"

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            ollama_url=os.getenv("NEXORA_OLLAMA_URL", cls.ollama_url).rstrip("/"),
            model=os.getenv("NEXORA_MODEL", cls.model),
        )
