import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
data = {"id": 1, "title": "Updated Student Record",
        "body": "Department: Computer Engineering", "userId": 1}
try:
    response = requests.put(url, json=data, timeout=10)
    response.raise_for_status()
    print("Status:", response.status_code)
    print("Updated data:", response.json())
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
