"""Entry point: load -> classify -> report."""
import json

from triage.classifier import CachedClassifier
from triage.fake_llm import fake_llm
from triage.loader import load_tickets
from triage.report import build_report


def main() -> None:
    tickets, stats = load_tickets("tickets.jsonl")
    print("Data quality:", stats)

    classifier = CachedClassifier(fake_llm)
    # TODO: classify each ticket, merge result into the ticket dict
    # TODO: build_report, write report.json (default=str for datetimes), print a summary
    print("Cache hits:", classifier.hits)


if __name__ == "__main__":
    main()
