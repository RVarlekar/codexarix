import argparse

from sera.assistant import Assistant
from sera.config import config


def run_text_mode(assistant: Assistant) -> None:
    print(f"{config.assistant_name} is ready. Type 'exit' to quit.")
    while True:
        try:
            text = input("you> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if text.lower() in ("exit", "quit"):
            break
        if not text:
            continue
        print(f"{config.assistant_name}> {assistant.handle(text)}")


def run_voice_mode(assistant: Assistant) -> None:
    from sera.voice import Voice

    voice = Voice()
    print(f"{config.assistant_name} is listening. Press Ctrl+C to quit.")
    while True:
        try:
            heard = voice.listen()
        except KeyboardInterrupt:
            break
        except RuntimeError as exc:
            print(f"Voice error: {exc}")
            break
        if not heard:
            continue
        print(f"you> {heard}")
        reply = assistant.handle(heard)
        print(f"{config.assistant_name}> {reply}")
        if config.tts_enabled:
            try:
                voice.speak(reply)
            except RuntimeError as exc:
                print(f"TTS error: {exc}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Sera assistant")
    parser.add_argument("--voice", action="store_true", help="Run in voice mode instead of text mode")
    args = parser.parse_args()

    assistant = Assistant()
    if args.voice:
        run_voice_mode(assistant)
    else:
        run_text_mode(assistant)


if __name__ == "__main__":
    main()
