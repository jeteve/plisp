# Interface Contract: Lisp Interpreter Core

## Public Functions

### `parse(code: str) -> LispValue`
- **Description**: Parses a Lisp code string into its internal `LispValue` representation.
- **Input**: `str` representing a single Lisp expression.
- **Output**: `LispValue` (e.g., `LispNumber`, `LispList`).
- **Error Handling**: Raises `ParseError` for malformed input (e.g., mismatched parentheses).

### `evaluate(expr: LispValue, env: Environment) -> LispValue`
- **Description**: Evaluates a `LispValue` within a given `Environment`.
- **Input**: 
    - `expr`: The `LispValue` to evaluate.
    - `env`: The `Environment` in which to evaluate it.
- **Output**: The evaluated `LispValue`.
- **Behavior**: Uses a trampoline internally to support Tail Call Optimization (TCO). Handles macro expansion before evaluation.

### `run(code: str, env: Optional[Environment] = None) -> LispValue`
- **Description**: Convenience function to parse and evaluate a Lisp code string.
- **Input**: 
    - `code`: The Lisp expression string.
    - `env`: Optional existing environment.
- **Output**: The evaluated result as a `LispValue`.
