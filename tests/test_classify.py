import pytest

from pyci_demo import classify


@pytest.mark.parametrize(
    ("value", "expected"),
    [(1, "positive"), (-1, "negative"), (0, "zero")],
)
def test_classify(value: int, expected: str) -> None:
    assert classify(value) == expected
