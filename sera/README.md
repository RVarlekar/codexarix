# Sera

A local Jarvis-style assistant: text or voice in, an offline LLM (via [Ollama](https://ollama.com)) as the brain, and a small pluggable skills system for things the LLM shouldn't handle itself (opening apps, volume, web search, smart home).

## Setup

1. Install [Ollama](https://ollama.com) and pull a model:
   ```bash
   ollama pull llama3.2
   ```
2. Create a virtual environment and install dependencies:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
   If `pyaudio` fails to build on Windows, install a prebuilt wheel instead:
   ```bash
   pip install pipwin
   pipwin install pyaudio
   ```
3. Copy `.env.example` to `.env` and adjust as needed.

## Run

Text mode:
```bash
python main.py
```

Voice mode (needs a working microphone and speakers):
```bash
python main.py --voice
```

## Skills

Skills live in `sera/skills/`. Each one registers keyword triggers; if none match, the message falls through to the LLM for a normal conversational reply.

- `system_control.py` — open whitelisted apps, control volume (Windows only)
- `web_search.py` — DuckDuckGo search for quick lookups
- `smart_home.py` — Home Assistant REST API calls (set `HOME_ASSISTANT_URL` / `HOME_ASSISTANT_TOKEN` in `.env`)

Add a new skill by creating a module in `sera/skills/`, decorating a handler with `@register(name=..., keywords=[...])`, and importing it at the bottom of `sera/skills/__init__.py`.
