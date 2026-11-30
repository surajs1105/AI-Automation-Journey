# Python 5: Program using the datetime module
from datetime import datetime, date, timedelta

now = datetime.now()
print("Current date and time:", now)
print("Date only            :", date.today())
print("Formatted            :", now.strftime("%d %B %Y, %I:%M %p"))
print("Year / Month / Day   :", now.year, now.month, now.day)

print("7 days from today    :", date.today() + timedelta(days=7))

# Days until a target date (ASCEND 365 started in Nov 2026 - change as you like)
target = date(2027, 1, 1)
print("Days until 1 Jan 2027:", (target - date.today()).days)
