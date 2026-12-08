"""Example 02: Dynamic module loading with importlib

This example demonstrates using importlib for dynamic module loading,
where the module name is determined at runtime rather than written
statically in the code.
"""

import importlib


def load_module_dynamically(module_name):
    """Load a module dynamically by name."""
    try:
        module = importlib.import_module(module_name)
        return module
    except ModuleNotFoundError:
        print(f"Module '{module_name}' not found")
        return None


def execute_module_function(module_name, function_name, *args):
    """Load a module and execute a specific function."""
    module = load_module_dynamically(module_name)
    if module:
        try:
            func = getattr(module, function_name)
            return func(*args)
        except AttributeError:
            print(f"Function '{function_name}' not found in module '{module_name}'")
    return None


if __name__ == "__main__":
    # Dynamically import the os module (normally done with import os at top)
    os_module = load_module_dynamically("os")
    if os_module:
        print(f"os module loaded successfully")
        print(f"  Current directory: {os_module.getcwd()}")
    
    # Try to import a non-existent module
    nonexistent = load_module_dynamically("nonexistent_module_xyz")
    if nonexistent is None:
        print("Handled missing module gracefully")