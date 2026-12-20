# Day 44 - HTTP request = method + path + headers + optional body
import json

method = "POST"
path = "/students"
headers = {
    "Host": "api.example.com",
    "Content-Type": "application/json",
    "Accept": "application/json",
}
body = json.dumps({"name": "Suraj", "branch": "CSE"})
headers["Content-Length"] = str(len(body))

raw_request = f"{method} {path} HTTP/1.1\r\n"
for key, value in headers.items():
    raw_request += f"{key}: {value}\r\n"
raw_request += "\r\n" + body                 # blank line separates headers from the body

print(raw_request.replace("\r\n", "\n"))

print("\n--- the GET example from the lesson ---")
print("GET /students HTTP/1.1\nHost: api.example.com\nAccept: application/json")
