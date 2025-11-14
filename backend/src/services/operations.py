from __future__ import annotations

from typing import Optional, Tuple

PRECISION = 6
DIVIDE_BY_ZERO_MESSAGE = "Cannot divide by zero"


def _round(value: float) -> float:
    """Round calculator outputs to a predictable number of decimal places."""
    return round(value, PRECISION)


def add(a: float, b: float) -> float:
    """Return the sum of two operands."""
    return _round(a + b)


def subtract(a: float, b: float) -> float:
    """Return the difference of two operands (a - b)."""
    return _round(a - b)


def multiply(a: float, b: float) -> float:
    """Return the product of two operands."""
    return _round(a * b)


def divide(a: float, b: float) -> float:
    """Return the quotient of two operands (raises on divide-by-zero)."""
    if b == 0:
        raise ZeroDivisionError(DIVIDE_BY_ZERO_MESSAGE)
    return _round(a / b)


def divide_safe(a: float, b: float) -> Tuple[Optional[float], Optional[str]]:
    """Return a tuple of (result, message) handling divide-by-zero gracefully."""
    if b == 0:
        return None, DIVIDE_BY_ZERO_MESSAGE
    return _round(a / b), None
