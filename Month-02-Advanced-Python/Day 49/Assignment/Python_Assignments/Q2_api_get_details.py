import requests
try:
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    r.raise_for_status(); d = r.json()
    print("Status:", r.status_code, "User ID:", d["userId"],
          "Post ID:", d["id"], "Title:", d["title"])
except requests.exceptions.RequestException as e: print("Request failed:", e)
