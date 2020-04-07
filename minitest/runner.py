"""Test execution engine supporting setup/teardown hooks and result tracking."""

import time
import traceback
from dataclasses import dataclass, field
from typing import List, Optional

from minitest.assertions import AssertionFailure
from minitest.decorators import TestCase
from minitest.discovery import DiscoveredModule, discover


STATUS_PASS = "PASS"
STATUS_FAIL = "FAIL"
STATUS_SKIP = "SKIP"
STATUS_ERROR = "ERROR"


@dataclass
class TestResult:
    """Outcome of executing a single TestCase."""

    test_case: TestCase
    status: str
    duration_ms: float
    message: Optional[str] = None
    traceback_text: Optional[str] = None


@dataclass
class SuiteSummary:
    """Aggregated results across all executed test modules."""

    results: List[TestResult] = field(default_factory=list)
    total_duration_ms: float = 0.0

    @property
    def passed(self) -> int:
        return sum(1 for r in self.results if r.status == STATUS_PASS)

    @property
    def failed(self) -> int:
        return sum(1 for r in self.results if r.status == STATUS_FAIL)

    @property
    def skipped(self) -> int:
        return sum(1 for r in self.results if r.status == STATUS_SKIP)

    @property
    def errors(self) -> int:
        return sum(1 for r in self.results if r.status == STATUS_ERROR)

    @property
    def total(self) -> int:
        return len(self.results)

    @property
    def ok(self) -> bool:
        return self.failed == 0 and self.errors == 0


class TestRunner:
    """Executes discovered test modules and collects structured results."""

    def run_modules(self, modules: List[DiscoveredModule]) -> SuiteSummary:
        summary = SuiteSummary()
        suite_start = time.perf_counter()

        for mod in modules:
            for case in mod.tests:
                result = self._run_single(mod, case)
                summary.results.append(result)

        summary.total_duration_ms = (time.perf_counter() - suite_start) * 1000.0
        return summary
