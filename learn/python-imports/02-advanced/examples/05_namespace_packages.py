"""Example 05: Implicit namespace packages

This example demonstrates Python's implicit namespace packages,
which allow packages to span across multiple directories without
requiring a __init__.py file.
"""

# This example shows the concept of namespace packages
# In Python 3.3+, packages don't need __init__.py

# Demonstrate finding packages in different locations
import importlib.util
import os


def find_namespace_packages(base_dir):
    """Find all namespace packages under a base directory."""
    packages = []
    
    for item in os.listdir(base_dir):
        item_path = os.path.join(base_dir, item)
        if os.path.isdir(item_path):
            # Check if it's a namespace package (no __init__.py needed in Python 3.3+)
            # or a regular package
            init_path = os.path.join(item_path, "__init__.py")
            if os.path.exists(init_path):
                packages.append(f"{base_dir}.{item}")  # Regular package
            else:
                packages.append(f"namespace:{base_dir}.{item}")  # Namespace package
    
    return packages


if __name__ == "__main__":
    # Show sys.path entries
    print("sys.path entries:")
    for p in __import__("sys").path[:5]:
        print(f"  {p}")
    
    # Check for packages in the learning directory
    learn_dir = os.path.join(os.getcwd(), "learn", "python-imports")
    if os.path.exists(learn_dir):
        packages = find_namespace_packages(learn_dir)
        print(f"\nItems in {learn_dir}:")
        for pkg in packages:
            print(f"  {pkg}")