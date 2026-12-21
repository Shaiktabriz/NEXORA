# NEXORA

**A small, local-first AI assistant starter project.**

NEXORA is an open-source foundation for experimenting with a private AI assistant that can connect to a locally hosted Ollama model. It provides a simple command-line chat interface, a clean provider boundary, configuration through environment variables, and tests that run without an AI server.

> Status: starter release (v0.1.0). This repository is a newly created foundation, not the full NEXORA V3 desktop application previously discussed.

## Features

- Local-first design: connects to Ollama on your machine by default.
- No API key required when using a local Ollama server.
- Configurable model and endpoint.
- Conversation context during a session.
- Clear separation between CLI, configuration, and model provider.
- Unit tests using a mocked HTTP response.
- No telemetry or background network activity.

## Requirements

- Python 3.10+
- Optional: [Ollama](https://ollama.com/) with a model downloaded, such as `qwen2.5:3b`.

## Quick start

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

Start Ollama and pull a model:

```bash
ollama pull qwen2.5:3b
```

Run NEXORA:

```bash
python -m nexora
```

Optional configuration:

```bash
# Windows PowerShell
$env:NEXORA_MODEL="qwen2.5:3b"
$env:NEXORA_OLLAMA_URL="http://localhost:11434"

# macOS/Linux
export NEXORA_MODEL="qwen2.5:3b"
export NEXORA_OLLAMA_URL="http://localhost:11434"
```

## Commands

- Type a message to chat.
- Type `/clear` to clear the conversation.
- Type `/exit` or press Ctrl+C to quit.

## Run tests

```bash
pip install -r requirements-dev.txt
python -m pytest
```

## Privacy and security

NEXORA sends prompts only to the Ollama endpoint configured by the user. With the default endpoint, that is the local machine. If you change the endpoint to a remote server, prompts will be sent there. Do not put passwords, API keys, or other secrets into prompts.

## Roadmap

- Desktop interface
- Pluggable model providers
- Document ingestion with explicit user-selected files
- Tool permissions and approval prompts
- Conversation export/import
- More automated tests and platform packaging

## Contributing

Issues and pull requests are welcome. Please include reproduction steps for bugs and tests for behavior changes.

## License

MIT. See [LICENSE](LICENSE).
