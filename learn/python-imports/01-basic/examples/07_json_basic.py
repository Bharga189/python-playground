"""Example 07: JSON encoding and decoding

This example demonstrates JSON encoding and decoding.
"""

import json

if __name__ == "__main__":
    # Sample data
    data = {
        "name": "Alice",
        "age": 30,
        "city": "New York",
        "hobbies": ["reading", "hiking", "coding"]
    }
    
    # Encoding Python dict to JSON string
    json_str = json.dumps(data, indent=2)
    print("JSON string:")
    print(json_str)
    
    # Decoding JSON string back to Python dict
    loaded = json.loads(json_str)
    print("\nLoaded dict:", loaded)
    print("Name from loaded:", loaded["name"])
    
    # Writing to file
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)
    print("\nWrote JSON to data.json")
    
    # Reading from file
    with open("data.json", "r") as f:
        loaded_from_file = json.load(f)
    print("Read from file:", loaded_from_file)