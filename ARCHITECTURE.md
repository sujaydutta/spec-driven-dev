# Architecture

## Overview

spec-driven-dev is a spec-driven Python development environment designed with clarity, testability, and maintainability as first-class concerns. This document outlines architectural decisions, design patterns, and rationale.

The project includes a fully-configured development container for consistent, reproducible development experiences across all platforms.

## Design Philosophy

### Spec-Driven Development

All architectural decisions originate from feature specifications:
- **Specifications** (`spec.md`) define requirements, user scenarios, and success criteria
- **Plans** (`plan.md`) document architectural choices and technical approach
- **Data Models** (`data-model.md`) define entities, relationships, and contracts
- **Tasks** (`tasks.md`) convert designs into executable implementation steps

This ensures:
- ✅ Architecture is traceable to business requirements
- ✅ Design decisions are documented and reviewable
- ✅ Implementation stays aligned with intended design
- ✅ Future maintainers understand the "why" behind architectural choices

### Engineering Principles

All decisions must align with [speckit.constitution](./speckit.constitution):

**Code Quality**:
- Clarity over cleverness
- Single Responsibility Principle
- Consistency in patterns and idioms
- Comprehensive documentation

**Testing**:
- Test pyramid: many unit tests, fewer integration tests, minimal E2E
- 90%+ coverage target for core logic
- Isolated, idempotent tests
- Fast execution (typically < 100ms per test)

**Performance**:
- Synchronous operations: < 100ms target
- Async restructuring required for operations exceeding 100ms
- Efficient resource utilization

**UX/API Consistency**:
- Predictable interaction models
- Clear, actionable error messages
- Consistent naming and patterns across modules

## Development Container Architecture

### Why Dev Containers?

Dev containers ensure:
- ✅ **Consistency**: All developers use identical environment
- ✅ **Reproducibility**: Same container definition across machines
- ✅ **Onboarding**: New contributors ready in minutes, not hours
- ✅ **Isolation**: No system dependency pollution
- ✅ **Cross-Platform**: Works on Linux, macOS, and Windows

### Container Specifications

**Image**: `python:3.11-slim`

**Pre-Installed**:
- Python 3.11 with pip
- Git and curl
- Build essentials for compiled packages
- pytest - Testing framework
- pytest-cov - Coverage reporting
- ruff - Linting and code analysis
- black - Code formatting
- mypy - Static type checking

**VS Code Extensions**:
- Python (ms-python.python)
- Pylance (ms-python.vscode-pylance)
- Ruff (charliermarsh.ruff)
- GitHub Copilot (GitHub.copilot, GitHub.copilot-chat)

**VS Code Settings**:
- Python default interpreter: `/usr/local/bin/python`
- Linting enabled with ruff
- Format on save with black
- Pytest for testing

**Mounts**:
- `.devcontainer/devcontainer.json`: Container configuration
- `.devcontainer/Dockerfile`: Container image definition
- SSH keys (read-only): For Git operations

### pyproject.toml Configuration

The project uses modern Python packaging with `pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=45", "wheel"]

[project]
name = "spec-driven-dev"
version = "0.1.0"
requires-python = ">=3.11"

[tool.pytest.ini_options]
testpaths = ["tests"]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.black]
line-length = 100
target-version = ["py311"]

[tool.mypy]
python_version = "3.11"
```

This enables:
- Unified tool configuration
- Easy dependency management
- Editable installation: `pip install -e .`
- Proper package distribution

## Current Architecture

### Project Structure

```
spec-driven-dev/
├── src/                           # Source code
│   └── hello_world.py            # Example module with main entry point
├── tests/                         # Unit tests (mirror src/ structure)
│   └── test_hello_world.py       # Tests for hello_world module
├── specs/                         # Feature specifications
│   └── 001-hello-world-python/   # Feature directory
│       ├── spec.md               # Requirements and acceptance criteria
│       ├── plan.md               # Technical design
│       ├── data-model.md         # Domain model and entities
│       ├── tasks.md              # Implementation task breakdown
│       └── checklists/
│           └── requirements.md   # Verification checklist
├── .devcontainer/                 # Development container configuration
│   ├── Dockerfile                # Container image definition
│   └── devcontainer.json         # VS Code dev container settings
├── .github/                       # GitHub configuration
│   ├── copilot-instructions.md   # Auto-generated development guidelines
│   ├── agents/                    # Custom Speckit agents
│   └── prompts/                   # Custom Speckit prompts
├── pyproject.toml                # Python project configuration
├── speckit.constitution          # Engineering principles
├── .instructions.md              # Workspace Copilot guidelines
└── README.md                      # Project overview
```

### Module Organization

Modules follow a flat, simple structure reflecting the current project scope:

- **`src/hello_world.py`**: Entry point demonstrating basic Python functionality
  - Clear function signatures with type hints
  - Comprehensive docstrings
  - Minimal dependencies (standard library only)

Tests mirror source structure:
- **`tests/test_hello_world.py`**: Unit tests validating hello_world module behavior

### Python Standard Library Only

**Rationale**: bank-core currently uses only the Python standard library to:
- Minimize external dependencies and security surface
- Demonstrate core concepts without dependency complexity
- Ensure maximum portability
- Reduce maintenance burden

**Future**: External dependencies may be introduced with explicit justification and Architecture review.

## Design Patterns

### Test-Driven Development (TDD)

All features follow TDD:
1. Write failing test capturing desired behavior
2. Implement minimal code to pass test
3. Refactor to meet quality standards
4. Verify 90%+ coverage

This ensures:
- ✅ Clear specification of behavior
- ✅ Complete test coverage
- ✅ Confidence in refactoring

### Docstring Convention (PEP 257)

All public functions require comprehensive docstrings:

```python
def hello_world() -> str:
    """
    Return a hello world greeting.
    
    This function demonstrates basic Python functionality and
    proper documentation practices.
    
    Returns:
        A string containing "Hello, World!" for output to console.
    
    Examples:
        >>> result = hello_world()
        >>> print(result)
        Hello, World!
    """
    return "Hello, World!"
```

Benefits:
- ✅ Self-documenting code
- ✅ IDE support and type hints
- ✅ Automatic documentation generation
- ✅ Clearer maintenance and modifications

### Type Hints

All functions use type hints:

```python
def process_data(items: list[str], multiplier: int) -> dict[str, int]:
    """Process a list of items and return counts."""
    return {item: len(item) * multiplier for item in items}
```

Benefits:
- ✅ Improved IDE autocomplete
- ✅ Static type checking support
- ✅ Self-documenting code
- ✅ Early error detection

## Data Model

### HelloWorld Program (001-hello-world-python)

**Purpose**: Demonstrate core Python functionality

**Contract**:
- Input: None (no parameters)
- Output: "Hello, World!" (string)
- Exit Code: 0 (success)

**Validation**:
- Output must be exactly "Hello, World!" (case-sensitive)
- No leading/trailing whitespace beyond newline
- No errors or exceptions on execution

See [specs/001-hello-world-python/data-model.md](./specs/001-hello-world-python/data-model.md) for complete specification.

## Testing Strategy

### Test Pyramid

```
      /\
     /E2E Tests\
    /  (Minimal) \
   /______________\
   /                \
  /  Integration    \
 / Tests (Few)      \
/__________________\
/                    \
| Unit Tests (Many)  |
|   (Fast, Isolated) |
|____________________|
```

**Unit Tests** (Foundation):
- Test individual functions in isolation
- Use fixtures for setup/teardown
- Mock external dependencies
- Target: Many, fast, deterministic

**Integration Tests** (Sparse):
- Verify components work together correctly
- Test against real (or stubbed) services
- Slower execution acceptable

**E2E Tests** (Rare):
- Only for critical user workflows
- Test actual deployment environment
- Highest confidence, highest cost

**Coverage Target**: 90%+ for core modules

## Dependency Management

### Current (Standard Library Only)

```
Python 3.11 → [Standard Library]
```

### Development Dependencies

```
pytest          # Test framework
ruff            # Linter and formatter
```

### Future Expansion

When adding external dependencies:
1. Document justification in feature specification
2. Architecture review required
3. Security and maintenance assessment
4. Update this document with rationale

## Error Handling & Logging

### Error Messages

All errors must provide:
1. What failed (clear description)
2. Why it failed (root cause)
3. How to fix it (actionable resolution)

### Logging

When logging is introduced:
- Use standard library `logging` module
- Structured logging with context
- Appropriate log levels (DEBUG, INFO, WARNING, ERROR)
- Document log format and levels

## Performance Targets

Based on [speckit.constitution](./speckit.constitution):

- **Synchronous Operations**: < 100ms target
- **Async Threshold**: Operations exceeding 100ms should be async
- **Memory**: Efficient resource usage, avoid unnecessary allocations
- **Startup**: Minimal initialization overhead

## Security Considerations

- No external dependencies unless vetted
- Input validation on all public APIs
- No hardcoded secrets or credentials
- Security review required for production deployments

## Evolution Strategy

### Versioning

When versioning is introduced, follow [Semantic Versioning](https://semver.org/):
- MAJOR: Incompatible API changes
- MINOR: Backward-compatible functionality
- PATCH: Bug fixes

### Backward Compatibility

Maintain backward compatibility within MAJOR versions. Deprecations require:
- User-facing notice
- Migration guide
- Minimum 2-release notice period

## Future Considerations

### Planned Architecture Improvements

1. **Module Organization**: Refactor into feature-based modules as codebase grows
2. **API Layer**: Define explicit public API contracts
3. **Error Handling**: Introduce custom exception hierarchy
4. **Logging**: Add structured logging throughout
5. **Configuration**: Implement configuration management for deployments

### Technology Decisions Pending

- Database technology (if needed)
- Web framework (if needed)
- API documentation tool (if needed)
- Performance profiling capabilities (if needed)

All additions require Architecture review and spec-driven justification.

## Reviewing Architecture Changes

### Process

1. **Specification**: Document required changes and rationale
2. **Plan**: Design implementation approach and impact analysis
3. **Review**: Architecture Guild review against constitution
4. **Implementation**: Proceed after approval
5. **Documentation**: Update this file, spec, and code documentation

### Principles

- Changes must maintain or improve code quality
- Performance targets must be maintained
- Testing requirements must be preserved
- Consistency with established patterns required

---

**Last Updated**: April 9, 2026
