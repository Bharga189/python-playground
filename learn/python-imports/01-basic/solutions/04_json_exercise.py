"""Solution 04: JSON exercise

Write a Python dict to a JSON file and read it back.
"""

import json

if __name__ == "__main__":
    person = {
        "name": "Alice",
        "age": 30,
        "hobby": "reading"
    }
    
    # Write to file
    with open("person.json", "w") as f:
        json.dump(person, f, indent=2)
    
    # Read from file
    with open("person.json", "r") as f:
        loaded = json.load(f)
    
    print("Loaded from file:", loaded)