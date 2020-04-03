"""Recursive discovery of test_*.py modules and registered test cases."""

import importlib.util
import inspect
import os
from dataclasses import dataclass, field
from types import ModuleType
from typing import Any, Callable, List, Optional

from minitest.decorators import TestCase


@dataclass
class DiscoveredModule:
    """Tests and lifecycle hooks collected from a single test module."""

    name: str
    path: str
    tests: List[TestCase] = field(default_factory=list)
    before_each_hooks: List[Callable[[], Any]] = field(default_factory=list)
    after_each_hooks: List[Callable[[], Any]] = field(default_factory=list)
