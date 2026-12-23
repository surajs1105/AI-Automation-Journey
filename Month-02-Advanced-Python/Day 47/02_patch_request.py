"""Day 47 learning program: PATCH selected fields of a resource."""
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
updated_data = {"title": "Updated Title Only"}

try:
    response = requests.patch(url, json=updated_data, timeout=10)
    response.raise_for_status()
    print("Status Code:", response.status_code)
    print("Updated Data:", response.json())
except requests.exceptions.RequestException as error:
    print("Error:", error)
