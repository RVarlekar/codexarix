import os
from dataclasses import dataclass, field

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    assistant_name: str = field(default_factory=lambda: os.getenv("ASSISTANT_NAME", "Sera"))
    ollama_host: str = field(default_factory=lambda: os.getenv("OLLAMA_HOST", "http://localhost:11434"))
    ollama_model: str = field(default_factory=lambda: os.getenv("OLLAMA_MODEL", "llama3.2"))
    tts_enabled: bool = field(default_factory=lambda: os.getenv("TTS_ENABLED", "true").lower() == "true")
    home_assistant_url: str = field(default_factory=lambda: os.getenv("HOME_ASSISTANT_URL", "").rstrip("/"))
    home_assistant_token: str = field(default_factory=lambda: os.getenv("HOME_ASSISTANT_TOKEN", ""))


config = Config()
