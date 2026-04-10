"""Unit tests for hello_world module."""

import pytest
from src.hello_world import main


def test_main_outputs_hello_world(capsys):
    """
    Test that main() outputs 'Hello, World!' to standard output.
    
    This test captures stdout and verifies that executing main()
    produces exactly the expected output string including the newline.
    """
    main()
    captured = capsys.readouterr()
    assert captured.out == "Hello, World!\n", (
        f"Expected 'Hello, World!\\n' but got {repr(captured.out)}"
    )


def test_main_returns_zero():
    """
    Test that main() returns exit code 0 (success).
    
    The main() function should return an integer exit code of 0
    to indicate successful execution.
    """
    result = main()
    assert result == 0, f"Expected exit code 0 but got {result}"


def test_main_no_exceptions():
    """
    Test that main() executes without raising any exceptions.
    
    The program should execute cleanly without any unhandled exceptions.
    Any exception raised is a test failure.
    """
    try:
        main()
    except Exception as e:
        pytest.fail(f"main() raised unexpected exception: {type(e).__name__}: {e}")
