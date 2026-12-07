import ctypes
import subprocess
import webbrowser

from . import register

APP_WHITELIST = {
    "notepad": "notepad.exe",
    "calculator": "calc.exe",
    "explorer": "explorer.exe",
    "file explorer": "explorer.exe",
    "task manager": "taskmgr.exe",
    "paint": "mspaint.exe",
}

VK_VOLUME_MUTE = 0xAD
VK_VOLUME_DOWN = 0xAE
VK_VOLUME_UP = 0xAF


def _press_media_key(vk_code: int) -> None:
    ctypes.windll.user32.keybd_event(vk_code, 0, 0, 0)
    ctypes.windll.user32.keybd_event(vk_code, 0, 2, 0)


@register(name="open_app", keywords=["open "])
def handle_open(text: str) -> str:
    target = text.lower().split("open ", 1)[1].strip()
    if target in ("browser", "web browser", "chrome"):
        webbrowser.open("https://www.google.com")
        return "Opening your browser."
    exe = APP_WHITELIST.get(target)
    if not exe:
        return f"I don't have '{target}' set up to open yet."
    subprocess.Popen(exe)
    return f"Opening {target}."


@register(name="volume", keywords=["volume up", "volume down", "mute"])
def handle_volume(text: str) -> str:
    lowered = text.lower()
    if "up" in lowered:
        _press_media_key(VK_VOLUME_UP)
        return "Volume up."
    if "down" in lowered:
        _press_media_key(VK_VOLUME_DOWN)
        return "Volume down."
    _press_media_key(VK_VOLUME_MUTE)
    return "Muted."
