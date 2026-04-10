# spec-driven-dev Development Guidelines

Auto-generated from all feature plans. Last updated: 2026-04-09

## Development Environment

**Recommended**: Use the dev container for consistent, reproducible development.

### Dev Container Setup
- Open folder in VS Code
- Click "Reopen in Container" when prompted
- All tools and dependencies are pre-installed

### Without Dev Container
- Python 3.11 required
- Install dev dependencies: `pip install -e ".[dev]"`

## Active Technologies

- Python 3.11 with full dev tooling
- Testing: pytest with coverage
- Linting: ruff
- Formatting: black
- Type Checking: mypy

## Project Structure

```text
src/
  hello_world.py        # Main Python script with type hints and docstrings
tests/
  test_hello_world.py   # Comprehensive unit tests
specs/                  # Feature specifications and design documentation
.devcontainer/          # Development container configuration
  Dockerfile            # Container image definition
  devcontainer.json     # VS Code container settings
pyproject.toml          # Python project configuration
```

## Commands

### Development
```bash
# Format code
black src/ tests/

# Run linter
ruff check src/ tests/

# Run type checker
mypy src/

# Run tests with coverage
pytest --cov=src --cov-report=html

# Install package in dev mode
pip install -e ".[dev]"
```

### Running
```bash
# Execute the main script
python -m src.hello_world
```

## Code Style

Python 3.11:
- PEP 8 compliance with black formatting (100 char line length)
- Type hints on all functions
- PEP 257 docstrings required
- Ruff linting enabled
- Mypy type checking

## Quality Standards

- **Coverage Target**: 90%+ line coverage for core modules
- **Type Checking**: Enabled via mypy
- **Code Formatting**: Enforced via black
- **Linting**: Ruff checks all code

## Recent Changes

- Migrated from bank-core to spec-driven-dev
- Added comprehensive dev container setup
- Configured pyproject.toml for modern Python packaging
- Added black and mypy to dev tooling
- Updated all documentation for dev container workflow

<!-- MANUAL ADDITIONS START -->
<!-- MANUAL ADDITIONS END -->

