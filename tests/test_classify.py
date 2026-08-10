import pytest

from pyci_demo import classify


@pytest.mark.parametrize(
    ("value", "expected"),
    [(1, "positive"), (-1, "negative"), (0, "zero")],
)
def test_classify(value: int, expected: str) -> None:
    assert classify(value) == expected


def test_deprecation_leaks() -> None:
    import warnings

    warnings.warn("removed in 2.0", DeprecationWarning, stacklevel=2)
    assert True
