import requests

url = "https://jsonplaceholder.typicode.com/posts/1"
try:
    response = requests.delete(url, timeout=10)
    response.raise_for_status()
    print("Status code:", response.status_code)
    print("Delete request completed.")
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
