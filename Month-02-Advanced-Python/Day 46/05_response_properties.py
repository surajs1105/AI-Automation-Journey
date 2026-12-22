# Day 46 - Response properties: status_code, headers, text, json(), url
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")

try:
    response = requests.get(f"{BASE}/users/1", timeout=10)

    print("status_code:", response.status_code)
    print("headers    :", dict(response.headers))
    print("text       :", response.text[:80], "...")      # raw body as text
    print("json()     :", response.json())                # parsed Python dict
    print("url        :", response.url)
    print("ok         :", response.ok)                    # True for status < 400
    print("elapsed    :", response.elapsed)
except requests.exceptions.RequestException as e:
    print("Error:", e)
