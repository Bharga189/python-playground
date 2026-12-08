"""Example 03: Detecting and avoiding circular imports

This example demonstrates the circular import problem and how to
resolve it by using lazy imports.
"""

# module_a.py equivalent
import sys
import os

# Prevent circular import by checking if module_b is already loading
_module_b_loaded = False


def load_module_b():
    """Load module B - uses lazy import to avoid circular dependency."""
    global _module_b_loaded
    
    if _module_b_loaded:
        return _imported_module_b
    
    # Lazy import - avoid importing module_b at module A's load time
    import module_b  # This would cause circular import if module_b imports module_a
    
    _imported_module_b = module_b
    _module_b_loaded = True
    return module_b


# module_b.py equivalent (would normally be in separate file)
# This is simulated here to show the pattern
def helper_function_in_b():
    """Function that would trigger circular import if imported at top level."""
    from module_a import load_module_b  # This creates the circular dependency
    result = load_module_b()
    return result


# Avoid circular import pattern - use lazy import inside function
def safe_function():
    """Function that safely uses module B without circular import issues."""
    # Import only when actually needed, not at module load time
    import module_b as mb
    return mb.helper_function_in_b()


if __name__ == "__main__":
    # This would work without circular import issues
    try:
        result = safe_function()
        print(f"Result: {result}")
    except ImportError as e:
        print(f"Import error (expected in this demo): {e}")