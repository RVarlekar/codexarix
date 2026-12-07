from dataclasses import dataclass
from typing import Callable, List, Optional


@dataclass
class Skill:
    name: str
    keywords: List[str]
    handler: Callable[[str], str]


_skills: List[Skill] = []


def register(name: str, keywords: List[str]):
    def decorator(func: Callable[[str], str]):
        _skills.append(Skill(name=name, keywords=keywords, handler=func))
        return func

    return decorator


def match(text: str) -> Optional[Skill]:
    lowered = text.lower()
    for skill in _skills:
        if any(keyword in lowered for keyword in skill.keywords):
            return skill
    return None


from . import system_control, web_search, smart_home  # noqa: E402,F401
