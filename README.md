# Ticket triage pipeline

Practice project: clean messy support tickets, classify them with an (unreliable) LLM, and produce a report.

## Run

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python make_data.py     # creates tickets.jsonl
python main.py
pytest
```

## The task

1. **Load and clean** (`triage/loader.py`): skip invalid JSON lines, dedupe by `id`, normalize `customer`,
   parse `created_at` (3 formats), drop empty text. Print a data quality summary.
2. **Classify** (`triage/classifier.py`): build prompt, validate output, retry up to 3 times, fall back to
   `other`/3, cache by normalized text.
3. **Report** (`triage/report.py`): count per category, avg urgency per customer, tickets per day, % fallback.
4. **Tests** (`tests/`): date parser, validator, retry/fallback.

Stretch: parallel classification with `ThreadPoolExecutor`, `argparse` CLI, how this scales to 50M tickets.

## Design decisions
_(fill in as you go)_

## Limitations / what I'd do next
_(fill in)_
