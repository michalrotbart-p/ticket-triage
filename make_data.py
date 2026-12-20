"""Generate a messy tickets.jsonl for the practice task."""
import json
import random

random.seed(1)

texts = [
    ("I was charged twice this month", "billing"),
    ("App crashes when I upload a file", "bug"),
    ("Please add dark mode", "feature_request"),
    ("How do I reset my password?", "how_to"),
    ("Refund me immediately, this is unacceptable!!!", "billing"),
    ("Export to CSV returns an empty file", "bug"),
]

rows = []
for i in range(200):
    text, _ = random.choice(texts)
    rows.append({
        "id": i,
        "created_at": random.choice([
            "2026-11-03T10:15:00Z", "03/11/2026 10:15", "2026-11-04", None, "garbage",
        ]),
        "customer": random.choice(["acme", "ACME ", "Globex", "initech", None]),
        "text": random.choice([text, text.upper(), "  " + text + "  ", "", None]),
    })

rows += random.sample(rows, 15)  # exact duplicates
rows.append({"id": 999, "text": "missing fields"})  # missing keys
random.shuffle(rows)

with open("tickets.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r) + "\n")
    f.write("{this is not valid json\n")  # corrupted line

print(f"Wrote {len(rows) + 1} lines to tickets.jsonl")
