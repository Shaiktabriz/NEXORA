from nexora.config import Settings
from nexora.provider import OllamaProvider


WELCOME = "NEXORA local assistant — /clear clears context, /exit quits.\n"


def main() -> None:
    settings = Settings.from_env()
    provider = OllamaProvider(settings.ollama_url, settings.model)
    messages: list[dict[str, str]] = []
    print(WELCOME)
    print(f"Model: {settings.model} | Server: {settings.ollama_url}")
    while True:
        try:
            prompt = input("\nYou> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            return

        if not prompt:
            continue
        if prompt.lower() in {"/exit", "/quit"}:
            print("Goodbye.")
            return
        if prompt.lower() == "/clear":
            messages.clear()
            print("Conversation cleared.")
            continue

        messages.append({"role": "user", "content": prompt})
        try:
            answer = provider.reply(messages)
        except Exception as exc:
            messages.pop()
            print(f"NEXORA error: {exc}")
            print("Check that Ollama is running and the selected model is installed.")
            continue
        messages.append({"role": "assistant", "content": answer})
        print(f"\nNEXORA> {answer}")
