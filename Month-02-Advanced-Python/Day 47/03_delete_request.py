"""Day 47 learning program: DELETE a resource."""
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.delete(url, timeout=10)
    response.raise_for_status()
    print("Status Code:", response.status_code)
    print("Resource deletion request completed.")
except requests.exceptions.RequestException as error:
    print("Error:", error)
