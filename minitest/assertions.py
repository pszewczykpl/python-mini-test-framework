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
