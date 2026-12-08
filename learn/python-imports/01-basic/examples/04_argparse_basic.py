"""Example 04: argparse for command-line arguments

This example demonstrates using argparse to parse command-line arguments.
"""

import argparse

if __name__ == "__main__":
    # Create the parser
    parser = argparse.ArgumentParser(description="Basic argparse example")
    
    # Add arguments
    parser.add_argument(
        "--name", 
        type=str, 
        default="World",
        help="Name to greet (default: World)"
    )
    parser.add_argument(
        "--count", 
        type=int, 
        default=1,
        help="Number of times to greet (default: 1)"
    )
    
    # Parse arguments
    args = parser.parse_args()
    
    # Use the parsed values
    for _ in range(args.count):
        print(f"Hello, {args.name}!")