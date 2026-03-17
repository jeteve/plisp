<!--
Sync Impact Report:
- Version change: N/A → 1.0.0
- List of modified principles:
  - [PRINCIPLE_1_NAME] → Code Quality
  - [PRINCIPLE_2_NAME] → Testing Standards
  - [PRINCIPLE_3_NAME] → User Experience Consistency
  - [PRINCIPLE_4_NAME] → Performance Requirements
  - [PRINCIPLE_5_NAME] → Simplicity & YAGNI
- Added sections:
  - Additional Constraints
  - Development Workflow
- Removed sections: None
- Templates requiring updates:
  - .specify/templates/plan-template.md (✅ updated)
  - .specify/templates/spec-template.md (✅ updated)
  - .specify/templates/tasks-template.md (✅ updated)
  - .gemini/commands/speckit.constitution.toml (✅ updated)
- Follow-up TODOs: None
-->

# plisp Constitution

## Core Principles

### Code

The main programming language is Python. This must use modern tooling like uv for projet structure and dependencies management, pytests for tests,
tests for code coverage. For linting and formatting code, ruff is used.

Always prefer pattern matching to multiple if statements. In general, reserve if statement to places where there's only 2 possible branches.

### Code Quality
All code must be idiomatic, readable, and maintainable. We prioritize simple abstractions over clever ones and strictly follow linting and formatting standards. Code reviews must verify architectural alignment and adherence to these standards.

### Coding style

Maintain clear separation between data models, core functional code and IO code, following the onion model. If core functional code requires some IO, you MUST use dependency injection idioms.

### Testing Standards

As this is a library, aim at 100% code coverage in unit tests. No integration tests are required.

Tests are not optional. Every feature must have comprehensive unit tests. We aim for high coverage but prioritize meaningful, resilient test cases that verify critical paths and edge cases. No feature is complete without accompanying tests.

### User Experience Consistency
The user interface—whether CLI or GUI—must remain intuitive and consistent. Consistent naming conventions, clear error messages, and predictable behavior are mandatory across all modules to ensure a seamless experience.

### Performance Requirements
Performance is a first-class citizen. Code must be optimized for efficiency, ensuring low latency and minimal resource consumption. We set and maintain strict performance benchmarks for all critical operations to prevent regressions.

### Simplicity & YAGNI
We adhere to YAGNI (You Ain't Gonna Need It). Build for today's requirements while keeping the architecture flexible enough for tomorrow. Avoid speculative complexity and keep dependencies minimal.

## Additional Constraints

The technology stack must be documented and strictly followed. Security best practices must be integrated into every layer of the development process. Third-party dependencies must be audited before inclusion.

## Development Workflow

All changes must be submitted via PRs. Each PR requires at least one approval and a successful CI/CD run. We use semantic versioning for all releases and maintain a clear, updated changelog.

## Governance

The constitution is the ultimate authority for development practices. Amendments must be proposed, reviewed, and approved by the project lead. All developers must be familiar with and comply with these principles.

**Version**: 1.0.0 | **Ratified**: 2026-03-17 | **Last Amended**: 2026-03-17
