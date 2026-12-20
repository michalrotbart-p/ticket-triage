"""Step 3: aggregate classified tickets into a report."""


def build_report(tickets: list[dict]) -> dict:
    """Each ticket has: customer, created_at (datetime|None), category, urgency, fallback.

    Return a dict with:
      - count per category
      - average urgency per customer
      - tickets per day
      - percentage of tickets that used the fallback
    """
    # TODO
    raise NotImplementedError
