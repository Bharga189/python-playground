"""Example 02: from module import function syntax

This example demonstrates importing specific functions from a module.
"""

from datetime import datetime, timedelta

if __name__ == "__main__":
    # Get current time
    now = datetime.now()
    print(f"Current time: {now}")
    
    # Calculate time 1 hour from now
    future = now + timedelta(hours=1)
    print(f"1 hour from now: {future}")
    
    # Format as string
    formatted = future.strftime("%Y-%m-%d %H:%M:%S")
    print(f"Formatted: {formatted}")