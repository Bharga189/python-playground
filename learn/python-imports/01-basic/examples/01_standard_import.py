"""Example 01: Standard import syntax

This example demonstrates the most basic way to import a module using
the `import` statement.
"""

import os

if __name__ == "__main__":
    # Print the current working directory
    print(f"Current working directory: {os.getcwd()}")
    
    # List files in the current directory
    print(f"Items in CWD: {os.listdir('.')}")