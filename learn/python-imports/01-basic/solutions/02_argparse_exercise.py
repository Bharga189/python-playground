"""Solution 02: argparse exercise

Create a script that accepts a --name greeting parameter and a --count
for number of times to greet.
"""

import argparse

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Greeting script")
    parser.add_argument("--name", type=str, default="World", help="Name to greet")
    parser.add_argument("--count", type=int, default=1, help="Number of times to greet")
    args = parser.parse_args()
    
    for _ in range(args.count):
        print(f"Hello, {args.name}!")