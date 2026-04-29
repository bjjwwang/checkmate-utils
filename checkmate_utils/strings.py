"""String utilities."""
from __future__ import annotations


def reverse_words(s: str) -> str:
    """Return s with the order of whitespace-separated words reversed.

    The original whitespace is collapsed to single spaces.

        >>> reverse_words("hello world  foo")
        'foo world hello'
    """
    return " ".join(reversed(s.split()))


def is_palindrome(s: str) -> bool:
    """Return True iff s reads the same forwards and backwards.

    Comparison is case-insensitive and ignores non-alphanumeric characters,
    so "A man, a plan, a canal: Panama" is a palindrome.

        >>> is_palindrome("A man, a plan, a canal: Panama")
        True
        >>> is_palindrome("hello")
        False
    """
    cleaned = "".join(c.lower() for c in s if c.isalnum())
    return cleaned == cleaned[::-1]
