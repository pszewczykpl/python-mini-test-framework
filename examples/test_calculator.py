"""Example test suite showcasing minitest features."""

from typing import List

from minitest import (
    after_each,
    assert_almost_equal,
    assert_equal,
    assert_raises,
    before_each,
    parametrize,
    skip,
    test,
)


history: List[str] = []


@before_each
def setup_history() -> None:
    history.clear()
    history.append("init")


@after_each
def cleanup_history() -> None:
    history.clear()


@test
def test_addition() -> None:
    assert_equal(2 + 3, 5)
    assert_equal(history, ["init"])


@parametrize("a, b, expected", [
    (2, 3, 6),
    (-1, 5, -5),
    (0, 99, 0),
])
def test_multiplication(a: int, b: int, expected: int) -> None:
    assert_equal(a * b, expected)


@test
def test_float_division() -> None:
    assert_almost_equal(10 / 3, 3.3333333, places=6)


@test
def test_zero_division_raises() -> None:
    with assert_raises(ZeroDivisionError):
        _ = 1 / 0


@skip("demonstration of skipped test")
def test_pending_feature() -> None:
    assert_equal(1, 2)
