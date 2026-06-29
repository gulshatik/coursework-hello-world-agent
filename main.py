#!/usr/bin/env python3
"""
Entry point for the Hello World Agent.

This script defines a simple function `hello()` that returns the string
'Hello, World!'. When executed as a standalone program it prints this
string to stdout.
"""

def hello() -> str:
    """
    Return the greeting message.

    Returns:
        str: The greeting 'Hello, World!'.
    """
    return "Hello, World!"


if __name__ == "__main__":
    print(hello())
