"""Solution 03: Create a package structure

Create a proper Python package with:
- Package directory with __init__.py
- At least one module with functions
- A setup.py or pyproject.toml for packaging
- The package should be importable
"""

import os
import sys

# Create package directory structure
package_dir = "myproject"
os.makedirs(package_dir, exist_ok=True)

# Create __init__.py
with open(os.path.join(package_dir, "__init__.py"), "w") as f:
    f.write('''"""myproject package"""
__version__ = "1.0.0"
''')

# Create math_utils.py
with open(os.path.join(package_dir, "math_utils.py"), "w") as f:
    f.write('''"""Math utilities."""


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b
''')

# Create setup.py
with open("setup.py", "w") as f:
    f.write('''from setuptools import setup, find_packages

setup(
    name="myproject",
    version="1.0.0",
    packages=find_packages(),
)
''')

print("Package structure created:")
print(f"  {package_dir}/")
print(f"    __init__.py")
print(f"    math_utils.py")
print(f"  setup.py")
print()
print("To install: pip install -e .")
print("Then import with: from myproject import math_utils")