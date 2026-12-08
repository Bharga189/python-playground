"""Example 05: datetime basic operations

This example demonstrates basic date and time operations using datetime.
"""

from datetime import datetime, timedelta, date

if __name__ == "__main__":
    # Current date and time
    now = datetime.now()
    print(f"Current date and time: {now}")
    
    # Current date only
    today = date.today()
    print(f"Today's date: {today}")
    
    # Yesterday and tomorrow
    yesterday = today - timedelta(days=1)
    tomorrow = today + timedelta(days=1)
    print(f"Yesterday: {yesterday}")
    print(f"Tomorrow: {tomorrow}")
    
    # Time delta
    delta = now - datetime(2020, 1, 1)
    print(f"Days since 2020-01-01: {delta.days}")