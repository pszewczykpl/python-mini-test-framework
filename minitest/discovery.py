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


def find_test_files(target_path: str) -> List[str]:
    """Return sorted list of test_*.py files under target_path."""
    if os.path.isfile(target_path):
        return [os.path.abspath(target_path)]

    found: List[str] = []
    for root, dirs, files in os.walk(target_path):
        dirs[:] = sorted(d for d in dirs if not d.startswith(".") and d != "__pycache__")
        for filename in sorted(files):
            if filename.startswith("test_") and filename.endswith(".py"):
                found.append(os.path.abspath(os.path.join(root, filename)))
    return found


def _load_module(filepath: str, module_name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(module_name, filepath)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load test module from {filepath}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
