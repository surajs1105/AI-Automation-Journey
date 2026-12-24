import requests
try:
    r=requests.get("https://jsonplaceholder.typicode.com/posts/1",timeout=10)
    print("Status:",r.status_code); print("Headers:",dict(r.headers)); print("JSON:",r.json())
except requests.exceptions.RequestException as e: print("Request failed:",e)
