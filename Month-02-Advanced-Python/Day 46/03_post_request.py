# Day 46 - POST request: create a resource with json=
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")
url = f"{BASE}/posts"

student = {
    "title": "Student Record",
    "body": "Name: Rahul, Department: CO",
    "userId": 1
}

try:
    response = requests.post(
        url,
        json=student,
        timeout=10
    )
    response.raise_for_status()
    print("Status Code:", response.status_code)       # 201 Created
    print("Response:", response.json())               # your fields + a generated id (101 on JSONPlaceholder)
except requests.exceptions.RequestException as e:
    print("Error:", e)

# JSONPlaceholder only SIMULATES creation: the new record is not really saved.
