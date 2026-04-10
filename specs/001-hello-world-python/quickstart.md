# Quick Start: Build a Hello World Program in Python

**Date**: April 8, 2026  
**Feature**: [spec.md](spec.md) | **Plan**: [plan.md](plan.md)

## Feature Overview

A simple Python script that prints "Hello, World!" to the console. This demonstrates a basic Python program that can be used to verify your Python 3.11 environment is properly configured.

## Prerequisites

- Python 3.11 or later
- pip (for installing test dependencies only)

## Getting Started

### 1. Verify Python Installation

```bash
python --version
# Output should show: Python 3.11.x or later
```

### 2. Run the Hello World Script

```bash
# If using directory structure (hello/hello_world.py):
python hello/hello_world.py

# If using flat structure (hello_world.py):
python hello_world.py
```

**Expected Output**:
```
Hello, World!
```

### 3. Verify Exit Code

```bash
python hello_world.py
echo $?  # Should print: 0
```

## Running Tests

### Install pytest (if not already installed)

```bash
pip install pytest
```

### Run Unit Tests

```bash
# From project root:
pytest test_hello_world.py -v

# Or if using directory structure:
pytest hello/test_hello_world.py -v
```

**Expected Output**:
```
test_hello_world.py::test_main_outputs_hello_world PASSED
test_hello_world.py::test_main_returns_zero PASSED
test_hello_world.py::test_main_no_exceptions PASSED
```

## File Structure

```
hello_world.py           # Main script
test_hello_world.py      # Unit tests
# Or:
hello/
  ├── hello_world.py
  ├── __init__.py
  └── test_hello_world.py
```

## Code Examples

### hello_world.py

```python
"""
Hello World Program - Demonstrates a basic Python script.

This module provides a simple 'hello world' program that outputs
"Hello, World!" to the console when executed.
"""

def main():
    """
    Print "Hello, World!" to the console.
    
    Returns:
        int: Exit code (0 for success)
    """
    print("Hello, World!")
    return 0

if __name__ == "__main__":
    exit(main())
```

### test_hello_world.py (Unit Tests)

```python
"""Unit tests for hello_world module."""

import subprocess
import sys
from hello_world import main

def test_main_outputs_hello_world(capsys):
    """Test that main() outputs 'Hello, World!'"""
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello, World!\n"

def test_main_returns_zero():
    """Test that main() returns 0"""
    result = main()
    assert result == 0

def test_main_no_exceptions():
    """Test that main() executes without exceptions"""
    try:
        main()
    except Exception as e:
        assert False, f"main() raised unexpected exception: {e}"
```

## Verifying the Feature

✓ Script executes without errors  
✓ Output is exactly "Hello, World!"  
✓ Exit code is 0  
✓ Unit tests pass  
✓ Code includes documentation  
✓ Works with Python 3.11  

## Next Steps

- Execute the script to verify setup
- Run the unit tests to validate functionality
- Review the code documentation
- Proceed to feature implementation tasks
