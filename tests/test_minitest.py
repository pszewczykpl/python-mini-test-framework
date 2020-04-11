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

    def test_discovery_hooks_parametrize_and_statuses(self) -> None:
        sample_code = '''
from minitest import after_each, assert_equal, before_each, parametrize, skip, test

events = []

@before_each
def setup():
    events.append("before")

@after_each
def teardown():
    events.append("after")

@test
def test_ok():
    assert_equal(events[-1], "before")

@test
def test_failing():
    assert_equal(1, 2, "numbers should match")

@test
def test_crashing():
    raise RuntimeError("boom")

@skip("not ready yet")
def test_skipped():
    assert_equal(True, False)

@parametrize("x, y", [(1, 2), (3, 4)])
def test_pair(x, y):
    assert_equal(x + 1, y)
'''
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "test_sample.py")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(sample_code)

            summary = run_tests(tmpdir)
            self.assertEqual(summary.total, 6)
            self.assertEqual(summary.passed, 3)
            self.assertEqual(summary.failed, 1)
            self.assertEqual(summary.errors, 1)
            self.assertEqual(summary.skipped, 1)
            self.assertFalse(summary.ok)

            statuses = [r.status for r in summary.results]
            self.assertIn(STATUS_PASS, statuses)
            self.assertIn(STATUS_FAIL, statuses)
            self.assertIn(STATUS_ERROR, statuses)
            self.assertIn(STATUS_SKIP, statuses)

            buf = io.StringIO()
            ConsoleReporter(stream=buf, use_color=False, verbose=True).report(summary)
            rendered = buf.getvalue()
            self.assertIn("Failures and Errors:", rendered)
            self.assertIn("not ready yet", rendered)
            self.assertIn("Ran 6 tests", rendered)

    def test_pattern_filtering_and_cli_exit_code(self) -> None:
        examples_dir = os.path.abspath(
            os.path.join(os.path.dirname(__file__), "..", "examples")
        )
        summary = run_tests(examples_dir, pattern="multiplication")
        self.assertEqual(summary.total, 3)
        self.assertEqual(summary.passed, 3)
        self.assertTrue(summary.ok)

        exit_code = cli_main([examples_dir, "--no-color"])
        self.assertEqual(exit_code, 0)


if __name__ == "__main__":
    unittest.main()
