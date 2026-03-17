# Data Model: Lisp Interpreter Core

## Entities

### LispValue (Abstract)
- **Description**: The base class for all Lisp types in the interpreter.
- **Subtypes**: `LispNumber`, `LispSymbol`, `LispList`, `LispFunction`, `LispMacro`.

### LispNumber
- **Fields**: 
    - `value`: Python `int` (supports arbitrary precision bignums).
- **Behavior**: Evaluates to itself.

### LispSymbol
- **Fields**:
    - `name`: `str` (the symbol identifier).
- **Behavior**: Evaluates to the value bound to this symbol in the current environment.

### LispList
- **Fields**:
    - `elements`: `List[LispValue]` (internal Python list for simplicity, though conceptually a linked list of cons cells).
- **Behavior**: Evaluates by treating the first element as a function or macro and the rest as arguments.

### LispFunction
- **Fields**:
    - `params`: `List[str]` (parameter names).
    - `body`: `LispValue` (the expression to evaluate).
    - `env`: `Environment` (the lexical environment where the function was defined).
- **Behavior**: When called, creates a new environment frame with params bound to arguments and evaluates the body. Supports TCO via trampoline.

### LispMacro
- **Fields**:
    - `params`: `List[str]`.
    - `body`: `LispValue`.
- **Behavior**: When called, the body is evaluated in a new environment, and the resulting Lisp code is then evaluated in the caller's environment.

### Environment
- **Fields**:
    - `frame`: `Dict[str, LispValue]` (current scope bindings).
    - `parent`: `Optional[Environment]` (parent lexical scope).
- **Behavior**: 
    - `lookup(name)`: Searches for a symbol binding in the current frame, then recursively in parent frames.
    - `define(name, value)`: Creates or updates a binding in the current frame.
