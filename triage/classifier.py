"""Step 2: classify tickets with an LLM (flaky!), with validation, retry, cache."""
from collections.abc import Callable

FALLBACK = {"category": "other", "urgency": 3, "fallback": True}


def build_prompt(text: str) -> str:
    # TODO: ask for JSON only: {"category": ..., "urgency": 1-5}
    raise NotImplementedError


def validate(raw: str) -> dict:
    """Parse raw LLM output. Raise ValueError if not valid JSON, the category
    is not allowed, or urgency is not an int in 1..5."""
    # TODO
    raise NotImplementedError


def classify(text: str, llm: Callable[[str], str], max_attempts: int = 3) -> dict:
    """Call llm, validate, retry up to max_attempts on TimeoutError/ValueError,
    then return FALLBACK. `llm` is passed in so tests can use a deterministic one."""
    # TODO
    raise NotImplementedError


class CachedClassifier:
    """Never classify the same normalized text twice. Track cache hits."""

    def __init__(self, llm: Callable[[str], str]):
        self.llm = llm
        self.cache: dict[str, dict] = {}
        self.hits = 0

    def __call__(self, text: str) -> dict:
        # TODO
        raise NotImplementedError
