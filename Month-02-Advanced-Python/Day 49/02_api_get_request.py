import requests
try:
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    r.raise_for_status()
    data = r.json()
    print("Status:", r.status_code, "User ID:", data["userId"],
          "Post ID:", data["id"], "Title:", data["title"])
except requests.exceptions.RequestException as e:
    print("API Error:", e)
