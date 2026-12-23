import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"
try:
    r = requests.get(f"{BASE_URL}/1", timeout=10)
    r.raise_for_status()
    print("GET:", r.status_code, r.json())

    r = requests.post(BASE_URL, json={
        "title": "Demo", "body": "Created with POST", "userId": 1
    }, timeout=10)
    r.raise_for_status()
    print("POST:", r.status_code, r.json())

    r = requests.put(f"{BASE_URL}/1", json={
        "id": 1, "title": "Replacement", "body": "Complete update", "userId": 1
    }, timeout=10)
    r.raise_for_status()
    print("PUT:", r.status_code, r.json())

    r = requests.patch(f"{BASE_URL}/1",
                       json={"title": "Patched title"}, timeout=10)
    r.raise_for_status()
    print("PATCH:", r.status_code, r.json())

    r = requests.delete(f"{BASE_URL}/1", timeout=10)
    r.raise_for_status()
    print("DELETE:", r.status_code, "request completed")
except requests.exceptions.RequestException as error:
    print("API request failed:", error)
