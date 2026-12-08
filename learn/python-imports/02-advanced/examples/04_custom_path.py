"""Example 04: Customizing sys.path at runtime

This example demonstrates how to customize the module search path
at runtime using sys.path.
"""

import sys


def add_custom_path(path_to_add):
    """Add a custom directory to sys.path."""
    if path_to_add not in sys.path:
        sys.path.insert(0, path_to_add)
        print(f"Added '{path_to_add}' to sys.path")
    else:
        print(f"'{path_to_add}' is already in sys.path")


def import_from_custom_location():
    """Try to import a module from a custom location."""
    # Example: Add a custom path and try to import
    # add_custom_path("/path/to/custom/modules")
    
    # For demonstration, show what's in sys.path
    print(f"sys.path entries ({len(sys.path)}):")
    for i, p in enumerate(sys.path[:5], 1):
        print(f"  {i}: {p}")
    
    # Note: Actually importing from a custom path would require
    # the path to be added first and the module to exist there


if __name__ == "__main__":
    import_from_custom_location()