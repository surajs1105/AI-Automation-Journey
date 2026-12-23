import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
try:
    response = requests.patch(
        url, json={"title": "New Title"}, timeout=10
    )
    response.raise_for_status()
    print("Status:", response.status_code)
    print("Response:", response.json())
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
