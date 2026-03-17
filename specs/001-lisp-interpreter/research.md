# Research: Lisp Interpreter Core

## Decision: Trampoline-based Evaluator for TCO
- **Rationale**: Python does not support native Tail Call Optimization and has a limited stack depth. To support TCO as required by the spec (FR-009), the evaluator will use a trampoline pattern where tail-recursive calls return a continuation object rather than calling the next function directly.
- **Alternatives considered**: 
    - **CPS (Continuation Passing Style)**: More complex to implement and reason about in Python.
    - **Increasing `sys.setrecursionlimit`**: Only a temporary fix; does not provide true TCO.

## Decision: Recursive Descent S-expression Parser
- **Rationale**: Lisp syntax is highly regular and well-suited for a recursive descent parser. This approach is simple, easy to test, and allows for clear error reporting on malformed expressions (SC-004).
- **Alternatives considered**: 
    - **Regex-based lexing/parsing**: Difficult to handle nested structures correctly.
    - **Parser generators (e.g., PLY, Lark)**: Violates the goal of minimizing external dependencies and pure Python implementation.

## Decision: Lexical Scoping with Linked-list Environments
- **Rationale**: To support lexical scoping (as clarified in the spec), environments will be implemented as a linked list of frames (dictionaries). When a function is created, it captures its definition environment, forming a closure.
- **Alternatives considered**: 
    - **Dynamic Scoping**: Rejected during the clarification phase in favor of more modern lexical scoping.
    - **Single flat dictionary**: Does not naturally support nested scopes or closures.

## Decision: Python Native `int` for Bignums
- **Rationale**: Python 3 `int` types are arbitrary precision by default (bignums). This perfectly aligns with the spec's requirement for arbitrary precision integers (FR-008) without additional implementation effort.
- **Alternatives considered**: 
    - **Custom bignum implementation**: Unnecessary given Python's built-in support; violates YAGNI.

## Decision: Python's `gc` for Lisp Value Memory Management
- **Rationale**: Python's built-in garbage collector (reference counting + cyclic GC) is robust and will automatically handle the reclamation of memory for Lisp values (FR-008) that are no longer reachable from the interpreter's root environment.
- **Alternatives considered**: 
    - **Custom mark-and-sweep**: Unnecessary and would be significantly slower than Python's native GC.
