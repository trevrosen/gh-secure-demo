import pytest

from fibkit import fibonacci, fibonacci_up_to


def test_fibonacci_returns_requested_count():
    assert fibonacci(0) == []
    assert fibonacci(1) == [0]
    assert fibonacci(10) == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]


def test_fibonacci_up_to_includes_limit():
    assert fibonacci_up_to(0) == [0]
    assert fibonacci_up_to(1) == [0, 1, 1]
    assert fibonacci_up_to(21) == [0, 1, 1, 2, 3, 5, 8, 13, 21]
    assert fibonacci_up_to(22) == [0, 1, 1, 2, 3, 5, 8, 13, 21]


@pytest.mark.parametrize("func", [fibonacci, fibonacci_up_to])
def test_rejects_negative_values(func):
    with pytest.raises(ValueError):
        func(-1)


@pytest.mark.parametrize("func", [fibonacci, fibonacci_up_to])
@pytest.mark.parametrize("value", [1.5, "3", True, None])
def test_rejects_non_int_values(func, value):
    with pytest.raises(TypeError):
        func(value)
