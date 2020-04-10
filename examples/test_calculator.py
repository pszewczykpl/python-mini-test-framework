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
