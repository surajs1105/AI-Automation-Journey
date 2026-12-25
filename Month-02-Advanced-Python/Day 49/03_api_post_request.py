import requests
post = {"title": "Python Revision", "body": "Learning API integration", "userId": 1}
try:
    r = requests.post("https://jsonplaceholder.typicode.com/posts",
                      json=post, timeout=10)
    r.raise_for_status()
    print("Status:", r.status_code)
    print("Response:", r.json())
except requests.exceptions.RequestException as e:
    print("API Error:", e)
