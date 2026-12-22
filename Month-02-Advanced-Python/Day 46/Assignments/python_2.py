# Python 2: Fetch posts using the query parameter userId=2
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")

try:
    response = requests.get(f"{BASE}/posts", params={"userId": 2}, timeout=10)
    response.raise_for_status()
    print("Requested URL:", response.url)
    posts = response.json()
    print(f"User 2 has {len(posts)} posts:")
    for post in posts:
        print(f"  [{post['id']}] {post['title']}")
except requests.exceptions.RequestException as e:
    print("Error:", e)
