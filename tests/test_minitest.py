"""Self-test suite for minitest using Python's standard unittest."""

import io
import os
import tempfile
import unittest

from minitest import (
    AssertionFailure,
    ConsoleReporter,
    assert_equal,
    assert_raises,
    run_tests,
)
from minitest.__main__ import main as cli_main
from minitest.runner import STATUS_ERROR, STATUS_FAIL, STATUS_PASS, STATUS_SKIP


class MiniTestFrameworkTest(unittest.TestCase):
    def test_assertions_raise_with_readable_diff(self) -> None:
        with self.assertRaises(AssertionFailure) as ctx:
            assert_equal({"a": 1, "b": 2}, {"a": 1, "b": 3})
        self.assertIn("expected", str(ctx.exception))
        self.assertIn("-{'a': 1, 'b': 3}", str(ctx.exception))

    def test_assert_raises_context_manager(self) -> None:
        with assert_raises(ValueError, match="bad input"):
            raise ValueError("received bad input")

        with self.assertRaises(AssertionFailure):
            with assert_raises(ValueError):
                _ = 1 + 1
