"""Assertion helpers with readable failure messages and diffs."""

import difflib
import pprint
from contextlib import contextmanager
from typing import Any, Iterator, Optional, Tuple, Type


class AssertionFailure(AssertionError):
    """Raised when a minitest assertion fails."""


def _format_diff(expected: Any, actual: Any) -> str:
    if isinstance(expected, str) and isinstance(actual, str):
        diff = list(
            difflib.unified_diff(
                expected.splitlines(keepends=True),
                actual.splitlines(keepends=True),
                fromfile="expected",
                tofile="actual",
            )
        )
        if diff:
            return "\n" + "".join(diff).rstrip()
    if isinstance(expected, (dict, list, tuple)) and type(expected) is type(actual):
        exp_lines = pprint.pformat(expected, width=60).splitlines(keepends=True)
        act_lines = pprint.pformat(actual, width=60).splitlines(keepends=True)
        diff = list(
            difflib.unified_diff(
                exp_lines,
                act_lines,
                fromfile="expected",
                tofile="actual",
            )
        )
        if diff:
            return "\n" + "".join(diff).rstrip()
    return ""


def assert_equal(actual: Any, expected: Any, message: Optional[str] = None) -> None:
    if actual != expected:
        prefix = f"{message}: " if message else ""
        diff = _format_diff(expected, actual)
        raise AssertionFailure(f"{prefix}expected {expected!r}, got {actual!r}{diff}")


def assert_not_equal(actual: Any, unexpected: Any, message: Optional[str] = None) -> None:
    if actual == unexpected:
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(f"{prefix}expected value different from {unexpected!r}")


def assert_true(value: Any, message: Optional[str] = None) -> None:
    if not bool(value):
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(f"{prefix}expected truthy value, got {value!r}")


def assert_false(value: Any, message: Optional[str] = None) -> None:
    if bool(value):
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(f"{prefix}expected falsy value, got {value!r}")


def assert_is_none(value: Any, message: Optional[str] = None) -> None:
    if value is not None:
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(f"{prefix}expected None, got {value!r}")


def assert_is_not_none(value: Any, message: Optional[str] = None) -> None:
    if value is None:
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(f"{prefix}expected non-None value")


def assert_in(member: Any, container: Any, message: Optional[str] = None) -> None:
    if member not in container:
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(f"{prefix}{member!r} not found in {container!r}")


def assert_almost_equal(
    actual: float,
    expected: float,
    places: int = 7,
    message: Optional[str] = None,
) -> None:
    if round(abs(actual - expected), places) != 0:
        prefix = f"{message}: " if message else ""
        raise AssertionFailure(
            f"{prefix}expected {expected!r} within {places} decimal places, got {actual!r}"
        )


@contextmanager
def assert_raises(
    expected_exception: Type[BaseException],
    match: Optional[str] = None,
) -> Iterator[None]:
    """Context manager asserting that a block raises the expected exception."""
    try:
        yield
    except expected_exception as exc:
        if match is not None and match not in str(exc):
            raise AssertionFailure(
                f"Exception {exc!r} did not contain expected substring {match!r}"
            ) from exc
        return
    except BaseException as exc:
        raise AssertionFailure(
            f"Expected {expected_exception.__name__}, but got {type(exc).__name__}: {exc}"
        ) from exc

    raise AssertionFailure(
        f"Expected {expected_exception.__name__} to be raised, but no exception occurred"
    )
