from ddgs import DDGS

from . import register

TRIGGERS = ("search for", "look up", "google ")


@register(name="web_search", keywords=list(TRIGGERS))
def handle_search(text: str) -> str:
    lowered = text.lower()
    query = text
    for trigger in TRIGGERS:
        if trigger in lowered:
            query = text[lowered.index(trigger) + len(trigger):].strip()
            break

    if not query:
        return "What would you like me to search for?"

    with DDGS() as ddgs:
        results = list(ddgs.text(query, max_results=3))

    if not results:
        return f"I couldn't find anything for '{query}'."

    lines = [f"Here's what I found for '{query}':"]
    for result in results:
        lines.append(f"- {result['title']}: {result['body']}")
    return "\n".join(lines)
