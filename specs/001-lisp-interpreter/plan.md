# Implementation Plan: Lisp Interpreter Core

**Branch**: `001-lisp-interpreter` | **Date**: 2026-03-17 | **Spec**: [specs/001-lisp-interpreter/spec.md](spec.md)
**Input**: Feature specification from `/specs/001-lisp-interpreter/spec.md`

## Summary
The goal is to build a robust Lisp interpreter in pure Python that supports core Common Lisp features including lexical scoping, traditional macros (`defmacro`), Tail Call Optimization (TCO), and arbitrary precision integers (bignums). The implementation will follow a modular approach with a dedicated parser, evaluator (using a trampoline for TCO), and an environment manager.

## Technical Context

**Language/Version**: Python 3.12+ (Pure Python)
**Primary Dependencies**: None (Standard Library only)
**Storage**: N/A (In-memory execution)
**Testing**: pytest (aiming for 100% coverage per constitution)
**Target Platform**: Any platform with Python 3.12+
**Project Type**: Library/CLI
**Performance Goals**: Basic expressions (depth < 3) evaluated in under 10ms
**Constraints**: Pure Python implementation, no external dependencies for core logic
**Scale/Scope**: Small to medium Lisp programs, focusing on correctness and core Lisp semantics

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Programming Language**: Python (Verified)
- **Tooling**: `uv` for project structure, `pytest` for tests (Verified)
- **Linting/Formatting**: `ruff` (Verified)
- **Architecture**: Onion model (Separation of parser, evaluator, and data models) (Verified)
- **Testing**: 100% unit test coverage requirement (Verified)
- **Simplicity/YAGNI**: Focused on core Lisp features without speculative complexity (Verified)

## Project Structure

### Documentation (this feature)

```text
specs/001-lisp-interpreter/
├── plan.md              # This file
├── research.md          # Phase 0 output
├── data-model.md        # Phase 1 output
├── quickstart.md        # Phase 1 output
├── contracts/           # Phase 1 output
└── tasks.md             # Phase 2 output
```

### Source Code (repository root)

```text
src/
├── plisp/
│   ├── __init__.py
│   ├── parser.py        # S-expression parser
│   ├── evaluator.py     # Trampoline-based evaluator
│   ├── types.py         # Lisp types (Symbol, List, etc.)
│   ├── env.py           # Lexical environment
│   └── macros.py        # Macro expansion logic
└── tests/
    └── unit/            # Comprehensive unit tests
```

**Structure Decision**: Single project structure using `src/` layout, which is idiomatic for Python libraries and aligns with the constitution's requirement for clear separation.

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Trampoline for TCO | Python lacks native TCO | Simple recursion would cause stack overflows for deep Lisp recursion |
