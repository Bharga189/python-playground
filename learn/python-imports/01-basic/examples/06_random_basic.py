"""Example 06: Random and secrets basic operations

This example demonstrates random number generation and secure random.
"""

import random
import secrets

if __name__ == "__main__":
    # Random integer between 1 and 100
    rand_num = random.randint(1, 100)
    print(f"Random integer 1-100: {rand_num}")
    
    # Random choice from a list
    colors = ["red", "green", "blue", "yellow"]
    choice = random.choice(colors)
    print(f"Random color: {choice}")
    
    # Random sample (unique items)
    sample = random.sample(colors, 2)
    print(f"Random sample (2): {sample}")
    
    # Secure random - for security-sensitive applications
    secure_num = secrets.randbelow(1000)  # 0 to 999
    print(f"Secure random number 0-999: {secure_num}")