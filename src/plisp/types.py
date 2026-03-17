from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from plisp.env import Environment

class LispValue:
    """Base class for all Lisp types."""
    pass

@dataclass(frozen=True)
class LispNumber(LispValue):
    """Represents a Lisp number (bignum via Python's int)."""
    value: int

@dataclass(frozen=True)
class LispSymbol(LispValue):
    """Represents a Lisp symbol."""
    name: str

@dataclass(frozen=True)
class LispList(LispValue):
    """Represents a Lisp list."""
    elements: tuple[LispValue, ...]

@dataclass(frozen=True)
class LispFunction(LispValue):
    """Represents a user-defined Lisp function."""
    params: tuple[str, ...]
    body: LispValue
    env: "Environment"  # Forward reference, will be handled at runtime or via typing

@dataclass(frozen=True)
class LispMacro(LispValue):
    """Represents a user-defined Lisp macro."""
    params: tuple[str, ...]
    body: LispValue
    env: "Environment"

@dataclass(frozen=True)
class LispCallable(LispValue):
    """Wraps a Python function that can be called from Lisp."""
    fn: callable

@dataclass(frozen=True)
class Continuation(LispValue):
    """Represents a tail call that should be processed by the trampoline."""
    val: LispValue
    env: "Environment"

class PlispError(Exception):
    """Base class for all Plisp errors."""
    pass

class ParseError(PlispError):
    """Raised when there is a syntax error in the Lisp code."""
    pass

class EvaluationError(PlispError):
    """Raised when there is an error during evaluation."""
    pass
