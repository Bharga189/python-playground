"""Example 01: Dynamic module loading with fallbacks

This example demonstrates how to dynamically load modules with proper
error handling and fallbacks, essential for production scenarios where
modules may be missing or optional.
"""

import importlib
import logging

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")


def safe_import(module_name, fallback=None):
    """Import a module gracefully, returning fallback if not found."""
    try:
        module = importlib.import_module(module_name)
        logging.info(f"Successfully imported '{module_name}'")
        return module
    except ModuleNotFoundError:
        logging.warning(f"Module '{module_name}' not found, using fallback")
        return fallback


def process_data_with_module(module_name, data):
    """Process data using a specific module, with graceful fallback."""
    mod = safe_import(module_name)
    if mod is None:
        # Fallback: simple processing without the module
        logging.info(f"Using fallback processing for {len(data)} items")
        return [x.upper() if isinstance(x, str) else x for x in data]
    
    # Use the module's functionality
    if hasattr(mod, "transform"):
        return mod.transform(data)
    elif hasattr(mod, "process"):
        return mod.process(data)
    else:
        logging.info(f"Module '{module_name}' loaded but has no transform/process function")
        return data


if __name__ == "__main__":
    sample_data = ["apple", "banana", "cherry", "date"]
    
    # Try to import json (always available in stdlib)
    json_mod = safe_import("json")
    if json_mod:
        print("json module available")
        serialized = json_mod.dumps(sample_data)
        print(f"Serialized: {serialized}")
    
    # Try to import a non-existent module with fallback
    # (simulating an optional third-party module)
    custom_mod = safe_import("nonexistent_optional_module", fallback="fallback_value")
    print(f"Custom module result: {custom_mod}")