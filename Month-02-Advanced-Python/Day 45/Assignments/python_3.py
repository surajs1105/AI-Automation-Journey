# Python 3: Fetch users with the requests library and display the first five names
#   pip install requests
# USERS_URL can override the address (handy for offline testing).
import os
import requests

url = os.environ.get("USERS_URL", "https://jsonplaceholder.typicode.com/users")

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()                # turns 4xx/5xx into an exception
    users = response.json()
except requests.exceptions.RequestException as error:
    print("Could not fetch users:", type(error).__name__)
else:
    print("First five users:")
    for number, user in enumerate(users[:5], start=1):
        print(f"{number}. {user['name']}")
