"""Unit tests for src/analyze.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from analyze import to_numeric_safe, classify_label  # noqa: E402


def test_to_numeric_safe():
    assert to_numeric_safe(None) is None
    assert to_numeric_safe("") is None
    assert to_numeric_safe("   ") is None
    assert to_numeric_safe("absent") is None
    assert to_numeric_safe("85") == 85.0
    assert to_numeric_safe("75.5") == 75.5
    assert to_numeric_safe("80%") == 80.0


def test_classify_label():
    subject, assessment, kind, max_marks = classify_label("ELA Quiz")
    assert subject == "ELA"
    assert assessment == "ELA Quiz"
    assert kind == "quiz"
    assert max_marks is None

    subject, _, kind, _ = classify_label("Science Percentage")
    assert subject == "Science"
    assert kind == "percentage"

    subject, _, kind, max_marks = classify_label("Math Unit Test | given marks (10)")
    assert subject == "Math"
    assert kind == "score"
    assert max_marks == 10.0

    assert classify_label(None) == ("Other", "", "score", None)
