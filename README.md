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
