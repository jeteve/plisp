---

description: "Task list for Lisp Interpreter Core implementation"
---

# Tasks: Lisp Interpreter Core

**Input**: Design documents from `/specs/001-lisp-interpreter/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/interface.md

**Tests**: ⚠️ **TDD REQUIRED** ⚠️. Write tests FIRST and ensure they FAIL before implementation. Aim for 100% code coverage per constitution.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3, US4)
- Include exact file paths in descriptions

## Path Conventions

- Single project layout: `src/plisp/`, `tests/unit/`

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Initialize Python project with `uv` in repository root
- [x] T002 Create directory structure `src/plisp/` and `tests/unit/` in repository root
- [x] T003 [P] Configure `ruff` and `pytest` in `pyproject.toml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Implement base `LispValue` and atom types (`LispNumber`, `LispSymbol`) in `src/plisp/types.py`
- [x] T005 Implement basic `Environment` with `lookup` and `define` in `src/plisp/env.py`
- [x] T006 [P] Implement base tokenizer and atom parsing in `src/plisp/parser.py`
- [x] T007 [P] Implement base evaluator for atomic expressions in `src/plisp/evaluator.py`

**Checkpoint**: Foundation ready - user story implementation can now begin

---

## Phase 3: User Story 1 - Evaluate Basic Arithmetic (Priority: P1) 🎯 MVP

**Goal**: Evaluate simple and nested arithmetic expressions (+, -, *, /) with bignum support.

**Independent Test**: `run("(+ 1 2)")` returns `3`; `run("(* 2 (+ 3 4))")` returns `14`.

### Tests for User Story 1

- [x] T008 [P] [US1] Create unit tests for basic and nested arithmetic in `tests/unit/test_arithmetic.py`

### Implementation for User Story 1

- [x] T009 [US1] Implement nested list parsing in `src/plisp/parser.py`
- [x] T010 [US1] Implement arithmetic builtins (+, -, *, /) using Python's native `int` in `src/plisp/evaluator.py`
- [x] T011 [US1] Implement recursive list evaluation in `src/plisp/evaluator.py`

**Checkpoint**: User Story 1 (MVP) functional and testable independently

---

## Phase 4: User Story 2 - Function Definition and Invocation (Priority: P2)

**Goal**: Define functions with `defun` and invoke them with lexical scoping and TCO.

**Independent Test**: `run("(defun sq (x) (* x x))")` followed by `run("(sq 4)")` returns `16`.

### Tests for User Story 2

- [x] T012 [P] [US2] Create unit tests for function definition, lexical scoping, and TCO in `tests/unit/test_functions.py`

### Implementation for User Story 2

- [x] T013 [US2] Implement `LispFunction` type with closure support in `src/plisp/types.py`
- [x] T014 [US2] Implement `defun` special form in `src/plisp/evaluator.py`
- [x] T015 [US2] Implement trampoline-based evaluation loop for Tail Call Optimization in `src/plisp/evaluator.py`

**Checkpoint**: User Story 2 functional and testable independently

---

## Phase 5: User Story 3 - List Manipulation (Priority: P3)

**Goal**: Perform `car`, `cdr`, `cons`, and `quote` operations on lists.

**Independent Test**: `run("(car '(1 2 3))")` returns `1`.

### Tests for User Story 3

- [x] T016 [P] [US3] Create unit tests for list manipulation and quoted lists in `tests/unit/test_lists.py`

### Implementation for User Story 3

- [x] T017 [US3] Implement `LispList` type and quoted list support in `src/plisp/types.py` and `src/plisp/parser.py`
- [x] T018 [US3] Implement `car`, `cdr`, `cons` builtins and `quote` special form in `src/plisp/evaluator.py`

**Checkpoint**: User Story 3 functional and testable independently

---

## Phase 6: User Story 4 - Macros (Requirement FR-007)

**Goal**: Support traditional non-hygienic `defmacro` for compile-time code transformation.

**Independent Test**: `run("(defmacro m (x) x)")` defined and expanded correctly.

### Tests for User Story 4

- [x] T019 [P] [US4] Create unit tests for macro definition and expansion in `tests/unit/test_macros.py`

### Implementation for User Story 4

- [x] T020 [US4] Implement `LispMacro` type in `src/plisp/types.py`
- [x] T021 [US4] Implement `defmacro` special form and macro expansion phase in `src/plisp/macros.py` and `src/plisp/evaluator.py`

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Final API cleanup and quality assurance

- [x] T022 Implement `run` and `parse` public API in `src/plisp/__init__.py`
- [x] T023 [P] Implement detailed error reporting for `ParseError` and runtime errors in `src/plisp/parser.py` and `src/plisp/evaluator.py`
- [x] T024 [P] Finalize documentation and validate `quickstart.md` examples
- [x] T025 [P] Run `ruff check` and verify 100% unit test coverage via `pytest-cov` (Mandatory per Constitution)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: Start immediately.
- **Foundational (Phase 2)**: Depends on Phase 1. BLOCKS all user stories.
- **User Stories (Phase 3-6)**: Depend on Phase 2. Can be worked on in parallel or sequentially (US1 → US2 → US3 → US4).
- **Polish (Phase 7)**: Depends on all user stories.

---

## Parallel Execution Examples

### Setup & Foundation
```bash
# T001 and T002 must be sequential, but T003 can run after T001
Task: "Configure ruff and pytest in pyproject.toml" (T003)
```

### User Story 1 (Arithmetic)
```bash
# Write tests while implementing parser changes
Task: "Create unit tests for arithmetic in tests/unit/test_arithmetic.py" (T008)
Task: "Implement nested list parsing in src/plisp/parser.py" (T009)
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Setup (Phase 1)
2. Complete Foundational (Phase 2)
3. Complete User Story 1 (Phase 3)
4. **VALIDATE**: Ensure `run("(+ 1 2)")` works and tests pass.

### Incremental Delivery

1. Foundation ready.
2. Add Arithmetic (US1) → MVP ready.
3. Add Functions (US2) → Advanced logic ready.
4. Add List Manipulation (US3) → Core Lisp features ready.
5. Add Macros (US4) → Extensibility ready.
