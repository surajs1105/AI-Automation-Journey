# Day 46 - GET and POST against a REAL server on localhost (no internet needed)
# Demonstrates params=, json= vs data=, status codes, raise_for_status() and timeouts.
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

import requests

POSTS = [{"userId": u, "id": i, "title": f"post {i} by user {u}"}
         for i, u in enumerate([1, 1, 2, 2, 3], start=1)]


class Handler(BaseHTTPRequestHandler):
    def reply(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parts = urlparse(self.path)
        query = parse_qs(parts.query)
        if parts.path == "/posts":
            result = POSTS
            if "userId" in query:
                result = [p for p in POSTS if str(p["userId"]) == query["userId"][0]]
            return self.reply(200, result)
        if parts.path == "/slow":
            time.sleep(1.5)
            return self.reply(200, {"slow": True})
        self.reply(404, {"error": "Not found"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        raw = self.rfile.read(length).decode()
        ctype = self.headers.get("Content-Type", "")
        if "json" in ctype:
            data = json.loads(raw)
        else:
            data = {k: v[0] for k, v in parse_qs(raw).items()}
        self.reply(201, {"id": len(POSTS) + 1, "received_as": ctype, **data})

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)
BASE = f"http://127.0.0.1:{server.server_port}"
threading.Thread(target=server.serve_forever, daemon=True).start()

# GET + query parameters
r = requests.get(f"{BASE}/posts", params={"userId": 2}, timeout=5)
print("GET  ", r.url, "->", r.status_code, [p["title"] for p in r.json()])

# POST with json=
r = requests.post(f"{BASE}/posts", json={"title": "Student Record", "userId": 1}, timeout=5)
print("POST json=", r.status_code, r.json())

# POST with data=
r = requests.post(f"{BASE}/posts", data={"title": "Form style", "userId": 1}, timeout=5)
print("POST data=", r.status_code, r.json())

# HTTP error
r = requests.get(f"{BASE}/users/9999", timeout=5)
print("GET  /users/9999 ->", r.status_code)
try:
    r.raise_for_status()
except requests.exceptions.HTTPError as e:
    print("HTTPError:", e)

# Timeout
try:
    requests.get(f"{BASE}/slow", timeout=0.5)
except requests.exceptions.Timeout:
    print("Timeout: the server needed 1.5 s but we only waited 0.5 s")

server.shutdown()
