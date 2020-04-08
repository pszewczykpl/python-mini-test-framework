"""Console reporter with optional ANSI colors and failure details."""

import sys
from typing import TextIO

from minitest.runner import (
    STATUS_ERROR,
    STATUS_FAIL,
    STATUS_PASS,
    STATUS_SKIP,
    SuiteSummary,
)


class ConsoleReporter:
    """Formats a SuiteSummary for terminal output."""

    COLORS = {
        STATUS_PASS: "\033[32m",
        STATUS_FAIL: "\033[31m",
        STATUS_ERROR: "\033[31m",
        STATUS_SKIP: "\033[33m",
    }
    RESET = "\033[0m"

    def __init__(
        self,
        stream: TextIO = sys.stdout,
        use_color: bool = True,
        verbose: bool = False,
    ) -> None:
        self.stream = stream
        self.use_color = use_color and stream.isatty()
        self.verbose = verbose

    def _colorize(self, status: str, text: str) -> str:
        if not self.use_color:
            return text
        color = self.COLORS.get(status, "")
        return f"{color}{text}{self.RESET}" if color else text

    def report(self, summary: SuiteSummary) -> None:
        for res in summary.results:
            tag = self._colorize(res.status, f"[{res.status}]")
            if self.verbose or res.status != STATUS_PASS:
                extra = f" ({res.message})" if res.status == STATUS_SKIP and res.message else ""
                self.stream.write(
                    f"{tag} {res.test_case.full_name} ({res.duration_ms:.2f} ms){extra}\n"
                )
            else:
                self.stream.write(f"{tag} {res.test_case.full_name}\n")

        failures = [r for r in summary.results if r.status in (STATUS_FAIL, STATUS_ERROR)]
        if failures:
            self.stream.write("\nFailures and Errors:\n")
            self.stream.write("-" * 60 + "\n")
            for res in failures:
                self.stream.write(f"{res.status}: {res.test_case.full_name}\n")
                if res.message:
                    self.stream.write(f"  {res.message}\n")
                if self.verbose and res.traceback_text:
                    self.stream.write(res.traceback_text + "\n")

        self.stream.write(
            f"\nRan {summary.total} tests in {summary.total_duration_ms:.2f} ms: "
            f"{summary.passed} passed, {summary.failed} failed, "
            f"{summary.errors} errors, {summary.skipped} skipped\n"
        )
