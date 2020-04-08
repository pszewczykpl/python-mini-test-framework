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


def parametrize(
    argnames: str,
    argvalues: Sequence[Any],
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
    """Run a test function multiple times with different argument sets."""
    names = [n.strip() for n in argnames.split(",") if n.strip()]

    def decorator(fn: Callable[..., Any]) -> Callable[..., Any]:
        setattr(fn, "_minitest_is_test", True)
        cases: List[Dict[str, Any]] = []
        for raw in argvalues:
            if len(names) == 1:
                if isinstance(raw, tuple) and len(raw) == 1:
                    cases.append({names[0]: raw[0]})
                else:
                    cases.append({names[0]: raw})
            else:
                if not isinstance(raw, (tuple, list)) or len(raw) != len(names):
                    raise ValueError(
                        f"Parametrize entry {raw!r} does not match argument names {names!r}"
                    )
                cases.append(dict(zip(names, raw)))
        setattr(fn, "_minitest_params", cases)
        return fn

    return decorator


def before_each(fn: Callable[[], Any]) -> Callable[[], Any]:
    """Register a module-level setup hook that runs before every test."""
    setattr(fn, "_minitest_hook", "before_each")
    return fn


def after_each(fn: Callable[[], Any]) -> Callable[[], Any]:
    """Register a module-level teardown hook that runs after every test."""
    setattr(fn, "_minitest_hook", "after_each")
    return fn
