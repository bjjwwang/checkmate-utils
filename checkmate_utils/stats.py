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


def count_inversions(arr):
    """Count inversions in arr.

    An inversion is a pair (i, j) with i < j and arr[i] > arr[j].
    Returns the number of such pairs.

        >>> count_inversions([1, 2, 3])
        0
        >>> count_inversions([3, 2, 1])
        3
        >>> count_inversions([2, 1, 3])
        1
    """
    n = len(arr)
    count = 0
    for i in range(n):
        for j in range(i + 1, n):
            if arr[j] > arr[i]:
                count += 1
    return count
