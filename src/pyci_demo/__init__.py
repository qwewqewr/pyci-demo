"""A deliberately small library so CI behaviour is the subject, not the code."""

__all__ = ["classify"]


def classify(n: int) -> str:
    """Return a coarse label for an integer."""
    if n > 0:
        return "positive"
    if n < 0:
        return "negative"
    return "zero"
