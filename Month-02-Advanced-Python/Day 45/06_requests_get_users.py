# Day 45 - Your first API request with the requests library (save as day45_api.py)
#   pip install requests
# The URL can be overridden with an environment variable (used for offline testing):
#   USERS_URL=http://127.0.0.1:8000/users python 06_requests_get_users.py
import os
import requests

url = os.environ.get("USERS_URL", "https://jsonplaceholder.typicode.com/users")

try:
    response = requests.get(url, timeout=10)             # always set a timeout
except requests.exceptions.RequestException as error:    # no internet, DNS failure, timeout...
    print("Request failed:", type(error).__name__)
else:
    print("Status Code:", response.status_code)

    if response.status_code == 200:
        users = response.json()
        for user in users[:5]:
            print("Name:", user["name"])
            print("Email:", user["email"])
            print("----------------")
    else:
        print("Request failed!")
