"""Step 1: read tickets.jsonl and clean it."""
from datetime import datetime

CATEGORIES = ("billing", "bug", "feature_request", "how_to", "other")


def parse_date(value) -> datetime | None:
    """Parse the 3 supported formats; return None if missing or unparseable.

    Formats seen in the data:
      2026-11-03T10:15:00Z
      03/11/2026 10:15   (day/month/year)
      2026-11-04
    """
    # TODO
    raise NotImplementedError


def load_tickets(path: str) -> tuple[list[dict], dict]:
    """Read the file line by line.

    Return (clean_tickets, stats) where stats counts:
    lines read, invalid json, duplicates, dropped (empty text), kept.
    """
    # TODO
    raise NotImplementedError
