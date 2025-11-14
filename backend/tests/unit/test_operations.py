import pytest

from backend.src.services import operations


def test_add():
    assert operations.add(2, 3) == 5


def test_subtract():
    assert operations.subtract(10, 4) == 6


def test_multiply():
    assert operations.multiply(1.5, 2) == 3.0


def test_divide():
    assert operations.divide(9, 3) == 3


def test_divide_by_zero_returns_none_and_message():
    result, message = operations.divide_safe(4, 0)
    assert result is None
    assert message == "Cannot divide by zero"


def test_divide_safe_success():
    result, message = operations.divide_safe(10, 2)
    assert result == 5
    assert message is None
