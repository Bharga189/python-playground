"""Example 03: OS and path operations

This example demonstrates file system operations using os and pathlib.
"""

import os
from pathlib import Path

if __name__ == "__main__":
    # Using os module
    cwd = os.getcwd()
    print(f"Current working directory (os): {cwd}")
    
    # Using pathlib
    p = Path(cwd) / "learn" / "python-imports"
    print(f"Path object: {p}")
    print(f"Exists: {p.exists()}")
    print(f"Is directory: {p.is_dir()}")
    print(f"Name: {p.name}")
    print(f"Suffix: {p.suffix}")
    
    # Common path operations
    print(f"Parent: {p.parent}")
    print(f"Parts: {p.parts}")