"""Decorators for registering tests, skips, parametrization, and hooks."""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple


@dataclass
class TestCase:
    """Represents a single runnable test invocation."""

    name: str
    module_name: str
    func: Callable[..., Any]
    args: Tuple[Any, ...] = ()
    kwargs: Dict[str, Any] = field(default_factory=dict)
    skip_reason: Optional[str] = None

    @property
    def full_name(self) -> str:
        return f"{self.module_name}::{self.name}"


def test(func: Optional[Callable[..., Any]] = None, *, name: Optional[str] = None) -> Callable[..., Any]:
    """Mark a function as a minitest test case."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        setattr(fn, "_minitest_is_test", True)
        setattr(fn, "_minitest_name", name or fn.__name__)
        return fn

    if func is not None:
        return decorator(func)
    return decorator


def skip(reason: str = "skipped") -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Mark a test function to be skipped with a reason."""

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        setattr(fn, "_minitest_is_test", True)
        setattr(fn, "_minitest_skip", reason)
        return fn

    return decorator
