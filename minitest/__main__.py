"""CLI entrypoint: python3 -m minitest [path]."""

import argparse
import sys
from typing import List, Optional

from minitest.reporter import ConsoleReporter
from minitest.runner import run_tests


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="minitest",
        description="Lightweight Python 3.8 testing framework",
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=".",
        help="File or directory to search for test_*.py files (default: current directory)",
    )
    parser.add_argument(
        "-k",
        "--pattern",
        default=None,
        help="Only run tests whose full name matches this substring",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Show timings and full tracebacks on failure",
    )
    parser.add_argument(
        "--no-color",
        action="store_true",
        help="Disable ANSI color output",
    )

    args = parser.parse_args(argv)
    summary = run_tests(args.path, pattern=args.pattern)
    reporter = ConsoleReporter(
        stream=sys.stdout,
        use_color=not args.no_color,
        verbose=args.verbose,
    )
    reporter.report(summary)
    return 0 if summary.ok else 1


if __name__ == "__main__":
    sys.exit(main())
