# Day 46 - GET with query parameters: params= builds ?userId=1 for you
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")
url = f"{BASE}/posts"

params = {
    "userId": 1
}

try:
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    print("Final URL:", response.url)            # .../posts?userId=1
    posts = response.json()

    for post in posts[:3]:
        print(post["title"])
except requests.exceptions.RequestException as e:
    print("Error:", e)

# Without a network you can still see how params= becomes a URL:
prepared = requests.Request("GET", "https://example.com/posts",
                            params={"userId": 1, "_limit": 3, "q": "hello world"}).prepare()
print("\nParams -> URL:", prepared.url)
