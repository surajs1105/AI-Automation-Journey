# Day 46 - GET request (save as day46_get.py).   pip install requests
# API_BASE can override the server (used for offline testing):
#   API_BASE=http://127.0.0.1:8766 python 01_get_users.py
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")
url = f"{BASE}/users"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()               # exception for 4xx / 5xx
    users = response.json()                   # JSON -> Python objects

    for user in users[:5]:
        print("Name:", user["name"])
        print("Email:", user["email"])
        print("----------------")

except requests.exceptions.RequestException as e:
    print("Error:", e)
