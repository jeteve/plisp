from typing import Dict, Optional

from plisp.types import EvaluationError, LispValue


class Environment:
    """Manages lexical scoping frames and symbol bindings."""
    
    def __init__(self, parent: Optional["Environment"] = None):
        self.frame: Dict[str, LispValue] = {}
        self.parent = parent

    def define(self, name: str, value: LispValue) -> None:
        """Binds a name to a value in the current frame."""
        self.frame[name] = value

    def set_value(self, name: str, value: LispValue) -> None:
        """
        Updates an existing binding for the name, searching up the parent hierarchy.
        If not found, defines in the current frame.
        """
        if name in self.frame:
            self.frame[name] = value
            return
        if self.parent is not None:
            self.parent.set_value(name, value)
            return
        # If not found anywhere, bind it in the current frame (simple behavior)
        self.frame[name] = value

    def lookup(self, name: str) -> LispValue:
        """Finds a binding for the name, searching up the parent hierarchy."""
        if name in self.frame:
            return self.frame[name]
        if self.parent is not None:
            return self.parent.lookup(name)
        raise EvaluationError(f"Symbol '{name}' not found")
