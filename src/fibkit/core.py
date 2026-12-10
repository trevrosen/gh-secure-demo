"""Fibonacci sequence helpers."""

from __future__ import annotations


def _validate_non_negative_int(value: int, name: str) -> None:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{name} must be an int, got {type(value).__name__}")
    if value < 0:
        raise ValueError(f"{name} must be non-negative, got {value}")


def fibonacci(count: int) -> list[int]:
    """Return the first ``count`` Fibonacci numbers, starting at 0.

    >>> fibonacci(7)
    [0, 1, 1, 2, 3, 5, 8]
    """
    _validate_non_negative_int(count, "count")
    sequence: list[int] = []
    current, following = 0, 1
    for _ in range(count):
        sequence.append(current)
        current, following = following, current + following
    return sequence


def fibonacci_up_to(limit: int) -> list[int]:
    """Return every Fibonacci number less than or equal to ``limit``.

    >>> fibonacci_up_to(10)
    [0, 1, 1, 2, 3, 5, 8]
    """
    _validate_non_negative_int(limit, "limit")
    sequence: list[int] = []
    current, following = 0, 1
    while current <= limit:
        sequence.append(current)
        current, following = following, current + following
    return sequence
