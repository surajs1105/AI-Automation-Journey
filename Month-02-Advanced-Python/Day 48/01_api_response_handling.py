import requests
url = "https://jsonplaceholder.typicode.com/posts/1"
try:
    r = requests.get(url, timeout=10)
    print("Status:", r.status_code)
    print("Headers:", r.headers)
    r.raise_for_status()
    print("JSON:", r.json())
except requests.exceptions.Timeout:
    print("Request timed out.")
except requests.exceptions.ConnectionError:
    print("Connection error.")
except requests.exceptions.RequestException as e:
    print("Request failed:", e)
