"""Day 47 learning program: PUT request (replace a resource representation)."""
import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
updated_data = {
    "id": 1,
    "title": "Updated Student Record",
    "body": "Department: Computer Engineering",
    "userId": 1
}

try:
    response = requests.put(url, json=updated_data, timeout=10)
    response.raise_for_status()
    print("Status Code:", response.status_code)
    print("Updated Data:", response.json())
except requests.exceptions.RequestException as error:
    print("Error:", error)
