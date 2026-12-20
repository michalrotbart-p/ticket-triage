import pytest

from triage.classifier import FALLBACK, classify, validate
from triage.loader import parse_date


def test_parse_date_iso_z():
    d = parse_date("2026-11-03T10:15:00Z")
    assert (d.year, d.month, d.day) == (2026, 11, 3)


def test_parse_date_garbage_is_none():
    assert parse_date("garbage") is None
    assert parse_date(None) is None


def test_validate_rejects_bad_category():
    with pytest.raises(ValueError):
        validate('{"category": "refunds", "urgency": 3}')


def test_validate_rejects_bad_urgency():
    with pytest.raises(ValueError):
        validate('{"category": "bug", "urgency": 9}')


def test_classify_falls_back_after_retries():
    calls = []

    def always_timeout(prompt):
        calls.append(1)
        raise TimeoutError

    result = classify("hello", always_timeout, max_attempts=3)
    assert result == FALLBACK
    assert len(calls) == 3
