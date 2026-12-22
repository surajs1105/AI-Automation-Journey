# Day 46 - data= vs json=  (no network needed: we only PREPARE the requests and inspect them)
import requests

payload = {"name": "Rahul", "department": "CO"}

with_data = requests.Request("POST", "https://example.com/students", data=payload).prepare()
with_json = requests.Request("POST", "https://example.com/students", json=payload).prepare()

print("data=payload")
print("  Content-Type:", with_data.headers["Content-Type"])
print("  body        :", with_data.body)

print("json=payload")
print("  Content-Type:", with_json.headers["Content-Type"])
print("  body        :", with_json.body)

print("\ndata= -> form encoding (name=Rahul&department=CO), for HTML-form style endpoints")
print("json= -> serialises the dict to JSON and sets Content-Type: application/json (REST APIs)")
