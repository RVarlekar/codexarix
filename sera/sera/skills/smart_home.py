import requests

from ..config import config
from . import register


def _call_service(domain: str, service: str, entity_id: str) -> str:
    if not config.home_assistant_url or not config.home_assistant_token:
        return "Smart home isn't configured yet. Set HOME_ASSISTANT_URL and HOME_ASSISTANT_TOKEN in .env."
    url = f"{config.home_assistant_url}/api/services/{domain}/{service}"
    headers = {"Authorization": f"Bearer {config.home_assistant_token}"}
    response = requests.post(url, headers=headers, json={"entity_id": entity_id}, timeout=5)
    response.raise_for_status()
    return "Done."


@register(name="smart_home", keywords=["turn on the", "turn off the", "turn on ", "turn off "])
def handle_smart_home(text: str) -> str:
    lowered = text.lower()
    turning_on = "turn on" in lowered
    trigger = "turn on" if turning_on else "turn off"
    device = lowered.split(trigger, 1)[1].strip().removeprefix("the ").strip()
    entity_id = f"light.{device.replace(' ', '_')}"
    try:
        return _call_service("light", "turn_on" if turning_on else "turn_off", entity_id)
    except requests.RequestException as exc:
        return f"Couldn't reach your smart home hub: {exc}"
