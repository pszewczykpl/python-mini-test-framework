# Python Mini Test Framework (`minitest`)

A lightweight, zero-dependency testing framework written in pure Python 3.8. Built to explore test discovery, custom assertions with readable diffs, decorators, and test lifecycle hooks.

## Features

- Recursive discovery of `test_*.py` modules
- `@test`, `@skip(reason)`, and `@parametrize(argnames, argvalues)` decorators
- Module-level `@before_each` and `@after_each` lifecycle hooks
- Rich assertion helpers (`assert_equal`, `assert_not_equal`, `assert_true`, `assert_false`, `assert_is_none`, `assert_is_not_none`, `assert_in`, `assert_almost_equal`, `assert_raises`) with unified diffs
- CLI runner with substring filtering (`-k`), verbose tracebacks (`-v`), and optional ANSI colors

## Requirements

- Python 3.8+

## Project Structure

```
minitest/
  __init__.py      Public API exports
  __main__.py      CLI entrypoint (python3 -m minitest)
  assertions.py    Assertion helpers and unified diff formatting
  decorators.py    @test, @skip, @parametrize, @before_each, @after_each
  discovery.py     Recursive test file discovery and module inspection
  reporter.py      Console output formatting
  runner.py        Test execution engine and result aggregation
examples/
  test_calculator.py  Sample test suite
tests/
  test_minitest.py    Self-test suite using unittest
```

## Quick Start

Run the included example suite:

```bash
python3 -m minitest examples -v
```

Filter tests by name:

```bash
python3 -m minitest examples -k multiplication
```

## Running Self-Tests

```bash
python3 -m unittest discover -s tests -v
```

Example output:

```
[PASS] test_calculator::test_addition (0.02 ms)
[PASS] test_calculator::test_multiplication[0: a=2, b=3, expected=6] (0.01 ms)
[PASS] test_calculator::test_multiplication[1: a=-1, b=5, expected=-5] (0.01 ms)
[PASS] test_calculator::test_multiplication[2: a=0, b=99, expected=0] (0.01 ms)
[PASS] test_calculator::test_float_division (0.01 ms)
[PASS] test_calculator::test_zero_division_raises (0.02 ms)
[SKIP] test_calculator::test_pending_feature (0.00 ms) (demonstration of skipped test)

Ran 7 tests in 0.14 ms: 6 passed, 0 failed, 0 errors, 1 skipped
```
