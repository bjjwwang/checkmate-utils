"""String utilities."""
from __future__ import annotations


def reverse_words(s: str) -> str:
    """Return s with the order of whitespace-separated words reversed.

    The original whitespace is collapsed to single spaces.

        >>> reverse_words("hello world  foo")
        'foo world hello'
    """
    return " ".join(reversed(s.split()))
