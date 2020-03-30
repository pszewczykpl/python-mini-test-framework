"""Lightweight custom testing framework for Python 3.8."""

from minitest.assertions import (
    AssertionFailure,
    assert_almost_equal,
    assert_equal,
    assert_false,
    assert_in,
    assert_is_none,
    assert_is_not_none,
    assert_not_equal,
    assert_raises,
    assert_true,
)
from minitest.decorators import (
    TestCase,
    after_each,
    before_each,
    parametrize,
    skip,
    test,
)
from minitest.reporter import ConsoleReporter
from minitest.runner import SuiteSummary, TestResult, TestRunner, run_tests

__all__ = [
    "AssertionFailure",
    "ConsoleReporter",
    "SuiteSummary",
    "TestCase",
    "TestResult",
    "TestRunner",
    "after_each",
    "assert_almost_equal",
    "assert_equal",
    "assert_false",
    "assert_in",
    "assert_is_none",
    "assert_is_not_none",
    "assert_not_equal",
    "assert_raises",
    "assert_true",
    "before_each",
    "parametrize",
    "run_tests",
    "skip",
    "test",
]
