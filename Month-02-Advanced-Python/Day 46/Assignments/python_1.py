# Python 1: GET all users from JSONPlaceholder and display their names
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")

try:
    response = requests.get(f"{BASE}/users", timeout=10)
    response.raise_for_status()
    users = response.json()
    print(f"{len(users)} users found:")
    for number, user in enumerate(users, start=1):
        print(f"{number:>2}. {user['name']}")
except requests.exceptions.RequestException as e:
    print("Error:", e)
