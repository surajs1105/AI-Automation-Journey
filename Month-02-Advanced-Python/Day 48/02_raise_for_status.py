import requests
try:
    r = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    r.raise_for_status()
    print("Request successful:", r.json()["title"])
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
