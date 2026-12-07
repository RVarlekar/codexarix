import ollama

from .config import config


class Brain:
    def __init__(self):
        self.client = ollama.Client(host=config.ollama_host)
        self.history = [
            {
                "role": "system",
                "content": (
                    f"You are {config.assistant_name}, a helpful voice and text assistant "
                    "running locally on the user's PC. Keep answers concise and conversational, "
                    "since they may be read aloud."
                ),
            }
        ]

    def reply(self, message: str) -> str:
        self.history.append({"role": "user", "content": message})
        result = self.client.chat(model=config.ollama_model, messages=self.history)
        content = result["message"]["content"]
        self.history.append({"role": "assistant", "content": content})
        return content
