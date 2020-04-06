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
