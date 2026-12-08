"""Example 01: Lazy import pattern for performance

This example demonstrates the lazy import pattern, where modules are
imported inside functions rather than at the top of the file. This
reduces startup time when the module is not always needed.
"""

def process_json_data(filepath):
    """Process JSON data - import json only when needed."""
    # Lazy import - json is only loaded when this function runs
    import json
    
    with open(filepath, "r") as f:
        data = json.load(f)
    return data


def process_csv_data(filepath):
    """Process CSV data - import csv only when needed."""
    # Lazy import - csv is only loaded when this function runs
    import csv
    
    with open(filepath, "r") as f:
        reader = csv.reader(f)
        rows = list(reader)
    return rows


if __name__ == "__main__":
    # If json module is not needed, it won't be loaded at startup
    print("Starting application...")
    data = process_json_data("data.json")
    print(f"Loaded {len(data)} items from JSON")