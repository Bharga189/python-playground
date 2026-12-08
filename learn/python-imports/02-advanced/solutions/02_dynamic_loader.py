"""Solution 02: Dynamic module loader

Implement a module loader that handles missing modules gracefully,
returning a fallback module or None instead of raising an error.
"""

import importlib


def safe_import(module_name, fallback=None):
    """Import a module gracefully, returning fallback if not found."""
    try:
        return importlib.import_module(module_name)
    except ModuleNotFoundError:
        return fallback


if __name__ == "__main__":
    # Test with existing module
    os_module = safe_import("os")
    if os_module:
        print("Successfully imported 'os'")
    
    # Test with non-existent module
    nonexistent = safe_import("nonexistent_module_xyz_fallback")
    if nonexistent is None:
        print("Handled missing module gracefully (returned None)")
    
    # Test with custom fallback
    fallback_module = safe_import("nonexistent_module", fallback="fallback_provided")
    print(f" Fallback result: {fallback_module}")