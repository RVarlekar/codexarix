from typing import Optional

try:
    import pyttsx3
    _TTS_AVAILABLE = True
except ImportError:
    _TTS_AVAILABLE = False

try:
    import speech_recognition as sr
    _STT_AVAILABLE = True
except ImportError:
    _STT_AVAILABLE = False


class Voice:
    def __init__(self):
        self.tts_engine = pyttsx3.init() if _TTS_AVAILABLE else None
        self.recognizer = sr.Recognizer() if _STT_AVAILABLE else None

    def speak(self, text: str) -> None:
        if not self.tts_engine:
            raise RuntimeError("pyttsx3 is not installed; run: pip install pyttsx3")
        self.tts_engine.say(text)
        self.tts_engine.runAndWait()

    def listen(self) -> Optional[str]:
        if not self.recognizer:
            raise RuntimeError(
                "speech_recognition is not installed; run: pip install SpeechRecognition pyaudio"
            )
        with sr.Microphone() as source:
            self.recognizer.adjust_for_ambient_noise(source)
            audio = self.recognizer.listen(source)
        try:
            return self.recognizer.recognize_google(audio)
        except sr.UnknownValueError:
            return None
        except sr.RequestError as exc:
            raise RuntimeError(f"Speech recognition service error: {exc}")
