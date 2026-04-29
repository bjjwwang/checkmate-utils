"""Tiny numeric / array helpers."""
from __future__ import annotations
from typing import Sequence


def mean(arr: Sequence[float]) -> float:
    """Arithmetic mean of a non-empty numeric sequence.

    Raises ValueError if the sequence is empty.
    """
    if not arr:
        raise ValueError("mean() of empty sequence")
    return sum(arr) / len(arr)
