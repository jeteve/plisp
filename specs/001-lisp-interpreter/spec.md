# Feature Specification: Lisp Interpreter Core

**Feature Branch**: `001-lisp-interpreter`  
**Created**: 2026-03-17  
**Status**: Draft  
**Input**: User description: "We are going to build a lisp interpreter, where the top level function of the interpreter takes a piece of common lisp code, inteprets it and returns the evaluation as a Lisp value."

## Clarifications

### Session 2026-03-17
- Q: What style of macro system should be implemented? → A: Traditional defmacro (Standard Common Lisp style, non-hygienic).
- Q: What type of variable scoping should the interpreter use? → A: Lexical Scoping.
- Q: How should memory management be handled for Lisp values? → A: Automatic Garbage Collection.
- Q: Should the interpreter support Tail Call Optimization (TCO)? → A: Supported.
- Q: What level of numeric precision should integers have? → A: Arbitrary Precision (Bignums).

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Evaluate Basic Arithmetic (Priority: P1)

As a developer, I want to evaluate simple Lisp arithmetic expressions so that I can perform basic calculations using the interpreter.

**Why this priority**: Fundamental capability required for any further development or testing of the interpreter.

**Independent Test**: Can be tested by passing `(+ 1 2)` to the top-level function and verifying the result is `3`.

**Acceptance Scenarios**:

1. **Given** a simple arithmetic expression `(+ 1 2)`, **When** evaluated, **Then** the result is `3`.
2. **Given** a nested expression `(* 2 (+ 3 4))`, **When** evaluated, **Then** the result is `14`.

---

### User Story 2 - Function Definition and Invocation (Priority: P2)

As a developer, I want to define my own functions and call them so that I can build more complex logic.

**Why this priority**: Enables the creation of reusable logic, a core requirement for a useful Lisp environment.

**Independent Test**: Define a function `(defun square (x) (* x x))` and then call `(square 4)`, verifying the result is `16`.

**Acceptance Scenarios**:

1. **Given** a function definition `(defun double (x) (+ x x))`, **When** followed by an invocation `(double 5)`, **Then** the result is `10`.

---

### User Story 3 - List Manipulation (Priority: P3)

As a developer, I want to perform standard list operations like `car`, `cdr`, and `cons` so that I can process structured data.

**Why this priority**: Lisp is designed for list processing; these operations are essential for its identity.

**Independent Test**: Pass `(car '(1 2 3))` to the interpreter and verify it returns `1`.

**Acceptance Scenarios**:

1. **Given** a list `(1 2 3)`, **When** `car` is applied, **Then** `1` is returned.
2. **Given** an element `a` and a list `(b c)`, **When** `cons` is applied, **Then** `(a b c)` is returned.

---

### User Story 4 - Metaprogramming with Macros (Priority: P3)

As a developer, I want to define non-hygienic macros so that I can extend the language syntax and perform compile-time transformations.

**Why this priority**: Required by FR-007; enables advanced Lisp patterns and syntactic abstractions.

**Independent Test**: Define `(defmacro unless (condition &rest body) `(if (not ,condition) (progn ,@body)))` and verify it expands and executes correctly.

**Acceptance Scenarios**:

1. **Given** a macro definition `(defmacro set-to-one (var) `(setq ,var 1))`, **When** invoked, **Then** the variable is correctly updated in the caller's environment.

### Edge Cases

- **Malformed Expressions**: How does the system handle an expression with mismatched parentheses?
- **Undefined Symbols**: How does the system handle an invocation of a function that hasn't been defined?
- **Division by Zero**: How does the system handle arithmetic division by zero?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST provide a top-level function for evaluating Lisp code.
- **FR-002**: The system MUST support core arithmetic operations: `+`, `-`, `*`, `/`.
- **FR-003**: The system MUST support symbol definitions using `defun` or similar standard constructs.
- **FR-004**: The system MUST support list manipulation operations: `car`, `cdr`, `cons`, and quoted lists.
- **FR-005**: The system MUST return evaluations as structured Lisp values (integers, symbols, lists).
- **FR-006**: The system MUST provide clear error feedback for malformed input or runtime errors (e.g., division by zero).
- **FR-007**: The system MUST support a traditional `defmacro` system for compile-time code transformation.
- **FR-008**: The system MUST provide automatic memory management (garbage collection) for Lisp values.
- **FR-009**: The interpreter MUST support Tail Call Optimization (TCO) to allow for deep recursion without stack overflow.

### Key Entities

- **Lisp Expression**: The input code to be interpreted, represented as a string or a structured object.
- **Lisp Value**: The result of an evaluation, which can be an atom (arbitrary precision integers, symbols) or a list.
- **Environment**: A mapping that stores symbol definitions (functions and variables) accessible during evaluation. The system MUST implement Lexical Scoping for variable resolution.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Standard Lisp arithmetic expressions, including those requiring arbitrary precision (bignums), are evaluated correctly with 100% accuracy.
- **SC-002**: Users can define and invoke functions within the same session/environment.
- **SC-003**: Basic expressions (depth < 3) are evaluated in under 10ms.
- **SC-004**: The system correctly identifies and reports syntax errors in malformed expressions.
