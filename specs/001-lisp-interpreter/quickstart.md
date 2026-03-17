# Quickstart: Lisp Interpreter Core

## Installation

Ensure you have Python 3.12+ installed. This project uses `uv` for dependency management.

```bash
uv sync
```

## Basic Usage

Evaluate a simple Lisp expression using the `run` function.

```python
from plisp import run, get_standard_env

# Basic arithmetic
result = run("(+ 1 2)")
print(result) # Output: LispNumber(value=3)

# Nested expression
result = run("(* 2 (+ 3 4))")
print(result) # Output: LispNumber(value=14)

# Persistent environment for definitions
env = get_standard_env()
run("(defun square (x) (* x x))", env)
result = run("(square 4)", env)
print(result) # Output: LispNumber(value=16)
```

## Running Tests

Execute tests using `pytest` to ensure correctness and maintain 100% code coverage.

```bash
pytest
```
