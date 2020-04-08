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


def collect_from_module(
    module: ModuleType,
    module_name: str,
    filepath: str,
    pattern: Optional[str] = None,
) -> DiscoveredModule:
    """Inspect a loaded module and extract test cases and hooks."""
    discovered = DiscoveredModule(name=module_name, path=filepath)

    members = inspect.getmembers(module, inspect.isfunction)
    members.sort(key=lambda item: item[1].__code__.co_firstlineno)

    for func_name, func in members:
        if func.__module__ != module.__name__:
            continue

        hook_type = getattr(func, "_minitest_hook", None)
        if hook_type == "before_each":
            discovered.before_each_hooks.append(func)
            continue
        if hook_type == "after_each":
            discovered.after_each_hooks.append(func)
            continue

        is_marked = getattr(func, "_minitest_is_test", False)
        if not is_marked and not func_name.startswith("test_"):
            continue

        base_name = getattr(func, "_minitest_name", func_name)
        skip_reason = getattr(func, "_minitest_skip", None)
        param_sets = getattr(func, "_minitest_params", None)

        if param_sets:
            for idx, kwargs in enumerate(param_sets):
                param_label = ", ".join(f"{k}={v!r}" for k, v in kwargs.items())
                case_name = f"{base_name}[{idx}: {param_label}]"
                if pattern and pattern.lower() not in f"{module_name}::{case_name}".lower():
                    continue
                discovered.tests.append(
                    TestCase(
                        name=case_name,
                        module_name=module_name,
                        func=func,
                        kwargs=kwargs,
                        skip_reason=skip_reason,
                    )
                )
        else:
            if pattern and pattern.lower() not in f"{module_name}::{base_name}".lower():
                continue
            discovered.tests.append(
                TestCase(
                    name=base_name,
                    module_name=module_name,
                    func=func,
                    skip_reason=skip_reason,
                )
            )

    return discovered


def discover(target_path: str, pattern: Optional[str] = None) -> List[DiscoveredModule]:
    """Discover all test modules and cases under target_path."""
    modules: List[DiscoveredModule] = []
    base = os.path.abspath(target_path if os.path.isdir(target_path) else os.path.dirname(target_path))

    for index, filepath in enumerate(find_test_files(target_path)):
        rel = os.path.relpath(filepath, base)
        display_name = os.path.splitext(rel)[0].replace(os.sep, ".")
        unique_mod_name = f"_minitest_loaded_{index}_{display_name.replace('.', '_')}"
        module = _load_module(filepath, unique_mod_name)
        discovered = collect_from_module(module, display_name, filepath, pattern=pattern)
        if discovered.tests:
            modules.append(discovered)

    return modules
