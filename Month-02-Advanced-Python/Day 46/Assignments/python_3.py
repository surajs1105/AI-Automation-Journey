# Python 3: POST a title, body and user ID, then display the response
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")

new_post = {
    "title": "My first API post",
    "body": "Created with requests.post() on Day 46",
    "userId": 1,
}

try:
    response = requests.post(f"{BASE}/posts", json=new_post, timeout=10)
    response.raise_for_status()
    print("Status code:", response.status_code)         # 201 = Created
    print("Response   :", response.json())
except requests.exceptions.RequestException as e:
    print("Error:", e)
