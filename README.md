# spec-driven-dev

A spec-driven Python development environment demonstrating engineering best practices with containerized development, comprehensive testing, and structured documentation.

## Quick Start

### Prerequisites

- **Docker Desktop** ([install](https://www.docker.com/products/docker-desktop))
- **VS Code** ([install](https://code.visualstudio.com/))
- **Dev Containers extension** ([install in VS Code](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers))

### Setup

1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd spec-driven-dev
   ```

2. Open in VS Code:
   ```bash
   code .
   ```

3. **Reopen in Container**:
   - VS Code will prompt "Reopen in Container" — click it
   - Or use command palette: `Dev Containers: Reopen in Container`
   - Wait for container build (2-3 minutes on first run)

4. All tools are now ready inside the container!

### Run Development Commands

Once inside the container:

```bash
# Run tests
pytest

# Run tests with coverage
pytest --cov=src --cov-report=html

# Format code
black src/ tests/

# Lint code
ruff check src/ tests/

# Type check
mypy src/

# Run the hello world example
python -m src.hello_world
```

See [QUICKSTART.md](./specs/001-hello-world-python/quickstart.md) for detailed setup instructions.

## Project Structure

```
src/                # Source code
tests/              # Unit tests
specs/              # Feature specifications and design documentation
  001-hello-world-python/
    spec.md         # Feature specification
    plan.md         # Implementation plan
    tasks.md        # Task breakdown
    data-model.md   # Data model documentation
.devcontainer/      # Development container configuration (REQUIRED)
  Dockerfile        # Container image with all tools
  devcontainer.json # VS Code dev container settings
pyproject.toml      # Python project configuration
```

## Container Environment

All development happens inside the container. Pre-installed tools:

- **Python 3.11**
- **Testing**: pytest, pytest-cov
- **Code Quality**: ruff (linting), black (formatting), mypy (type checking)
- **VCS**: Git
- **Build Tools**: build-essential for compiled packages

VS Code Extensions (auto-installed in container):
- Python
- Pylance  
- Ruff
- GitHub Copilot

## Development Workflow

1. **Open in container** (one-time: takes 2-3 minutes)
2. **Write/edit code** in src/ or tests/
3. **Run quality checks** before committing:
   ```bash
   black src/ tests/ && ruff check src/ tests/ && mypy src/ && pytest
   ```
4. **Commit and push** — all tools are consistent across team

## Key Files
