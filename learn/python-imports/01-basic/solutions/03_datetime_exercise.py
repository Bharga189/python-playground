"""Solution 03: datetime exercise

Use datetime to calculate the date 7 days from now and print it in
YYYY-MM-DD format.
"""

from datetime import datetime, timedelta

if __name__ == "__main__":
    today = datetime.now().date()
    seven_days = today + timedelta(days=7)
    print(seven_days.strftime("%Y-%m-%d"))