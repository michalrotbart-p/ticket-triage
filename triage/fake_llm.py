"""A flaky stand-in for a real LLM. Swap for a real API call later."""
import json
import random


def fake_llm(prompt: str) -> str:
    """Behaves like a flaky LLM: timeouts, broken JSON, invalid values."""
    r = random.random()
    if r < 0.1:
        raise TimeoutError("LLM timeout")
    if r < 0.2:
        return "Sure! Here you go: {category: billing"  # broken output
    if r < 0.25:
        return json.dumps({"category": "refunds", "urgency": 9})  # invalid values
    return json.dumps({
        "category": random.choice(["billing", "bug", "feature_request", "how_to", "other"]),
        "urgency": random.randint(1, 5),
    })
