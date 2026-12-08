"""Solution 01: Dynamic loader exercise

Implement a safe_import function that takes a module name and returns
the module if found, or None if not found (no exception should be raised).
Test with both an existing module (e.g., "os") and a non-existent module.
"""

import importlib


def safe_import(module_name):
    """Import a module gracefully, returning None if not found."""
    try:
        return importlib.import_module(module_name)
    except ModuleNotFoundError:
        return None


if __name__ == "__main__":
    # Test with existing module
    os_module = safe_import("os")
    if os_module:
        print("Successfully imported 'os'")
        print(f"  getcwd: {os_module.getcwd()[:] if hasattr(os_module, 'getcwd') else 'N/A'}")
    else:
        print("Failed to import 'os'")
    
    # Test with non-existent module
    nonexistent = safe_import("nonexistent_module_xyz")
    if nonexistent is None:
        print("Handled missing module gracefully (returned None)")
    else:
        print("Unexpected: should have returned None")