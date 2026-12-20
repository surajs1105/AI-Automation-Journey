# Python 4: A dictionary representing an HTTP request
import json

request = {
    "method": "POST",
    "url": "https://api.example.com/students",
    "headers": {
        "Content-Type": "application/json",
        "Accept": "application/json",
    },
    "body": {"name": "Suraj", "branch": "CSE"},
}

print("Method :", request["method"])
print("URL    :", request["url"])
print("Headers:")
for key, value in request["headers"].items():
    print(f"  {key}: {value}")
print("Body   :", json.dumps(request["body"]))
