# Day 46 - Handling common API errors and timeouts
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")

try:
    response = requests.get(f"{BASE}/users/9999", timeout=10)     # this user does not exist -> 404
    response.raise_for_status()
    print(response.json())
except requests.exceptions.HTTPError:
    print("HTTP error occurred!")
except requests.exceptions.Timeout:
    print("Request timed out!")
except requests.exceptions.RequestException as e:
    print("Other request error:", e)

# A timeout protects the program from waiting forever.
# (timeout=0.001 is deliberately too short so you can see the exception)
try:
    requests.get(f"{BASE}/users", timeout=0.001)
except requests.exceptions.Timeout:
    print("Timeout caught")
except requests.exceptions.RequestException as e:
    print("Request error:", type(e).__name__)
