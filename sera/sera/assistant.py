from .brain import Brain
from .config import config
from .skills import match


class Assistant:
    def __init__(self):
        self.brain = Brain()

    def handle(self, text: str) -> str:
        text = text.strip()
        if not text:
            return ""

        skill = match(text)
        if skill:
            try:
                return skill.handler(text)
            except Exception as exc:
                return f"Something went wrong running {skill.name}: {exc}"

        try:
            return self.brain.reply(text)
        except Exception as exc:
            return (
                "I can't reach the local language model. Make sure Ollama is running "
                f"and the '{config.ollama_model}' model is pulled. ({exc})"
            )
