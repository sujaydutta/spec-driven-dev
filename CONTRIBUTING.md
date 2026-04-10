# Contributing to spec-driven-dev

Thank you for your interest in contributing to spec-driven-dev! This document outlines our development practices and guidelines for contributing.

## Development Workflow

### 1. Understand Spec-Driven Development

spec-driven-dev uses a specification-driven approach:

- **Specifications** (`spec.md`) define what needs to be built and why
- **Plans** (`plan.md`) describe how to build it
- **Tasks** (`tasks.md`) break work into actionable steps

Before starting work, familiarize yourself with the feature specification in `specs/[feature-name]/`.

### 2. Set Up Your Environment

#### Option A: Using Dev Container (Recommended)

1. **Prerequisites**:
   - Install [Docker Desktop](https://www.docker.com/products/docker-desktop)
   - Install [VS Code](https://code.visualstudio.com/)
   - Install [Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers)

2. **Set Up**:
   - Clone the repository: `git clone <repo-url>`
   - Open the folder in VS Code
   - Click "Reopen in Container" when prompted (or use command palette: `Dev Containers: Reopen in Container`)
   - Wait for container to build (2-3 minutes on first run)
   - All tools are pre-installed and ready

#### Option B: Local Development

1. **Clone the repository**:
   ```bash
   git clone <repo-url>
   cd spec-driven-dev
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -e ".[dev]"
   ```

4. **Verify installation**:
   ```bash
   pytest --version
   ruff --version
   ```

### 3. Create or Update a Feature

#### For New Features

1. Use `/speckit.specify` to create a comprehensive specification
2. Use `/speckit.plan` to design the implementation approach
3. Use `/speckit.tasks` to generate task breakdown
4. Implement tasks in order, writing tests alongside code
5. Use `/speckit.implement` to guide the implementation process

#### For Bug Fixes

1. Create a minimal specification describing the issue and desired behavior
2. Write a failing test that reproduces the bug
3. Implement the fix
4. Verify the test passes

### 4. Code Quality Standards

**Python 3.11 Style**:
```python
def hello_world() -> str:
    """
    Return a hello world greeting.
    
    Returns:
        A string containing "Hello, World!"
    """
    return "Hello, World!"
```

**Requirements**:
- ✅ Type hints on all functions and public methods
- ✅ Comprehensive docstrings (PEP 257)
- ✅ Clear, readable code (PEP 8)
- ✅ Black formatting (100 char line length)
- ✅ Ruff linting (all enabled checks)
- ✅ Mypy type checking
- ✅ No external dependencies unless explicitly reviewed and approved

**Running Quality Checks**:
```bash
# Format code with black
black src/ tests/

# Check linting
ruff check .

# Run type checker
mypy src/

# All-in-one quality check
black src/ tests/ && ruff check src/ tests/ && mypy src/
```

**Testing Requirements**:
- ✅ Minimum 90% line coverage for core logic
- ✅ Unit tests in `tests/test_*.py` files
- ✅ Isolated, independent tests
- ✅ Clear test names that describe what's being tested

Example test structure:
```python
import pytest
from src.hello_world import hello_world

def test_hello_world_returns_greeting():
    """Test that hello_world returns the correct greeting."""
    result = hello_world()
    assert result == "Hello, World!"

def test_hello_world_type():
    """Test that hello_world returns a string."""
    result = hello_world()
    assert isinstance(result, str)
```

### 5. Before You Submit

- [ ] Code is formatted: `black src/ tests/`
- [ ] Tests pass: `pytest`
- [ ] Coverage meets minimum: `pytest --cov=src` (aim for 90%+)
- [ ] Linting passes: `ruff check src/ tests/`
- [ ] Type checking passes: `mypy src/`
- [ ] Code is documented with docstrings
- [ ] All tests pass with at least 90% coverage
- [ ] Commit messages are clear and reference specs/tasks where applicable

Quick verification command:
```bash
black src/ tests/ && ruff check src/ tests/ && mypy src/ && pytest --cov=src
```

### 6. Pull Request Process

1. Create a feature branch: `git checkout -b feature/brief-description`
2. Commit your changes with clear messages:
   ```
   feat: Add hello_world function for greeting users
   
   - Implements spec FR-001 and FR-002
   - Includes comprehensive unit tests
   - Reaches 100% coverage
   ```
3. Push and create a pull request
4. Ensure all CI checks pass
5. Request review from maintainers

## Engineering Principles

All contributions must adhere to our [engineering constitution](./speckit.constitution):

### Code Quality
- Clarity over cleverness
- Single Responsibility Principle
- Consistency in patterns
- Comprehensive documentation

### Testing
- Test pyramid: Many unit tests, fewer integration tests, minimal E2E tests
- Isolated tests with no interdependencies
- Fast, deterministic execution

### Performance
- Synchronous operations: < 100ms target
- Asynchronous for longer operations
- Efficient resource usage

## Getting Help

- **Questions about specs?** Review the feature's `spec.md`, `plan.md`, and `data-model.md`
- **Design questions?** Check [ARCHITECTURE.md](./ARCHITECTURE.md)
- **Code style?** See `.instructions.md` or our [engineering constitution](./speckit.constitution)
- **Test issues?** Review the implementation plan and acceptance criteria

## Project Structure

```
src/               # Source code
tests/             # Unit tests (mirror src/ structure)
specs/             # Feature specifications
  001-*/
    spec.md        # Requirements and acceptance criteria
    plan.md        # Technical design and approach
    tasks.md       # Implementation task breakdown
    data-model.md  # Data structures and domain model
```

## Common Commands

```bash
# Run all tests with coverage report
pytest
pytest --cov=src --cov-report=html

# Run specific test file
pytest tests/test_hello_world.py

# Format code
black src/ tests/

# Check linting
ruff check src/ tests/

# Run type checker
mypy src/

# Install in development mode
pip install -e .

# Install with dev dependencies
pip install -e ".[dev]"

# Run the main script
python -m src.hello_world
```

## Questions or Issues?

- **Found a bug?** Create a focused specification and test case
- **Have an idea?** Submit a feature specification first
- **Confused about the spec?** Use `/speckit.clarify` to get clarification

Thank you for contributing to bank-core! 🎉
