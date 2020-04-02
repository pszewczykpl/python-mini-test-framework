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
