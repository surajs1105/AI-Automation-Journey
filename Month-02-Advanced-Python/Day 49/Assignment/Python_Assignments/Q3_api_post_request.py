import requests
data = {"title": "Python Revision", "body": "Learning API integration", "userId": 1}
try:
    r = requests.post("https://jsonplaceholder.typicode.com/posts", json=data, timeout=10)
    r.raise_for_status(); print("Status:", r.status_code); print(r.json())
except requests.exceptions.RequestException as e: print("Request failed:", e)
