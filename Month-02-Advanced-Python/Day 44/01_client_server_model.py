# Day 44 - The client/server model: a request goes out, a response comes back
# (Simulated with plain dictionaries - no network needed.)

def server(request):
    """A tiny pretend server."""
    if request["method"] == "GET" and request["path"] == "/students":
        return {"status": 200, "reason": "OK",
                "headers": {"Content-Type": "application/json"},
                "body": '[{"name": "Suraj"}, {"name": "Amit"}]'}
    return {"status": 404, "reason": "Not Found", "headers": {}, "body": ""}


request = {"method": "GET", "path": "/students", "headers": {"Accept": "application/json"}}
print("Client -> Server:", request)
response = server(request)
print("Server -> Client:", response["status"], response["reason"])
print("Body            :", response["body"])

print("\nUnknown path:", server({"method": "GET", "path": "/teachers", "headers": {}})["status"])
