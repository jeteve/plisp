# Plisp - A Minimal Lisp Interpreter in Python

Plisp is a lightweight Lisp interpreter implemented in Python 3.12+. It supports basic arithmetic, user-defined functions, macros, and tail-call optimization (via a trampoline).

## Features

- **Standard Lisp Primitives**: `+`, `-`, `*`, `/`, `=`, `car`, `cdr`, `cons`, `list`.
- **Special Forms**: `defun`, `defmacro`, `setq`, `progn`, `if`, `quote`.
- **Lexical Scoping**: Functions capture their defining environment.
- **Macros**: Compile-time (expansion-time) code transformation.
- **Tail-Call Optimization**: Efficient recursion through a trampoline-based evaluator.
- **Custom Error Handling**: Detailed `ParseError` and `EvaluationError` reporting.

## Installation

Plisp uses `uv` for dependency management.

```bash
uv sync
```

## Quickstart

Evaluate a simple Lisp expression using the `run` function.

```python
from plisp import run

# Basic arithmetic
print(run("(+ 1 2)")) # Output: LispNumber(value=3)

# Define and call a function
run("(defun square (x) (* x x))")
print(run("(square 4)")) # Output: LispNumber(value=16)

# Macros
run("(defmacro unless (condition then) (list 'if condition (list 'quote (list)) then))")
print(run("(unless 0 42)")) # Output: LispNumber(value=42)
```

## Development

### Running Tests

```bash
uv run pytest
```

### Coverage Report

```bash
uv run pytest --cov=src --cov-report=term-missing
```

### Linting

```bash
uv run ruff check .
```

## License

MIT
