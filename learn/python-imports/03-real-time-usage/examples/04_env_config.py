"""Example 04: Configuration driven by environment variables

This example demonstrates how module imports and behavior can be
controlled via environment variables, a common pattern in production.
"""

import os


def get_module_for_format(format_name=None):
    """Get the appropriate module based on format configuration."""
    # Determine format from environment variable if not provided
    if format_name is None:
        format_name = os.environ.get("DATA_FORMAT", "json")
    
    # Select module based on configuration
    format_map = {
        "json": "json",
        "csv": "csv",
        "yaml": "yaml",  # would need pyyaml installed
        "xml": "xml",
    }
    
    module_name = format_map.get(format_name.lower())
    if not module_name:
        raise ValueError(f"Unknown format: {format_name}")
    
    # Dynamic import
    import importlib
    try:
        mod = importlib.import_module(module_name)
        return mod, module_name
    except ModuleNotFoundError:
        print(f"Warning: '{module_name}' module not available")
        return None, module_name


def process_data(data, format_name=None):
    """Process data using the configured format module."""
    mod, module_name = get_module_for_format(format_name)
    
    if mod is None:
        # Fallback: basic processing
        print(f"Using basic processing (no {module_name} module)")
        return [str(item).upper() for item in data]
    
    # Use module-specific functionality
    if hasattr(mod, "dumps"):
        return mod.dumps(data)
    elif hasattr(mod, "writer"):
        # csv writer pattern
        lines = []
        for row in data:
            lines.append(",".join(str(item) for item in row))
        return "\n".join(lines)
    else:
        return str(data)


if __name__ == "__main__":
    sample_data = ["apple", "banana", "cherry"]
    
    # Test with different environment settings
    for fmt in ["json", "csv", "yaml"]:
        # Set environment variable
        os.environ["DATA_FORMAT"] = fmt
        
        # Reset import caches for fair test
        for mod in ["json", "csv", "yaml"]:
            __import__(mod, fromlist=[""])
        
        result = process_data(sample_data)
        print(f"Format '{fmt}': {result[:80]}{'...' if len(result) > 80 else ''}")