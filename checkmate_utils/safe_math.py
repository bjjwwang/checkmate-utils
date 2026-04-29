"""Arithmetic helpers that don't blow up on edge inputs."""
from __future__ import annotations


def safe_modulo(a: int, b: int) -> int:
    """Return a % b. Raises ValueError when b == 0 instead of ZeroDivisionError."""
    if b == 0:
        raise ValueError("safe_modulo: divisor must be non-zero")
    return a % b


def safe_divide(a, b):
    """Divide a by b safely."""
    if b == 0:
        return None
    return a / b
