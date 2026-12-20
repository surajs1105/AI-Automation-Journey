# Day 44 - A REAL HTTP conversation, entirely on your own computer (localhost)
# We start a tiny server in a background thread and talk to it with urllib.
import json
import threading
import urllib.error
import urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer

STUDENTS = [{"id": 101, "name": "Suraj"}, {"id": 102, "name": "Amit"}]


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, payload=None, extra_headers=None):
        body = json.dumps(payload).encode() if payload is not None else b""
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/students":
            self._send(200, STUDENTS)
        elif self.path.startswith("/students/"):
            wanted = int(self.path.rsplit("/", 1)[1])
            match = [s for s in STUDENTS if s["id"] == wanted]
            self._send(200, match[0]) if match else self._send(404, {"error": "Student not found"})
        else:
            self._send(404, {"error": "Unknown path"})

    def do_POST(self):
        length = int(self.headers.get("Content-Length", 0))
        new = json.loads(self.rfile.read(length))
        new["id"] = 100 + len(STUDENTS) + 1
        STUDENTS.append(new)
        self._send(201, new)

    def do_DELETE(self):                         # not allowed on the collection
        self._send(405, {"error": "Method Not Allowed"}, {"Allow": "GET, POST"})

    def log_message(self, *args):                # keep the output clean
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)   # port 0 = pick any free port
base = f"http://127.0.0.1:{server.server_port}"
threading.Thread(target=server.serve_forever, daemon=True).start()


def call(method, path, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(base + path, data=data, method=method,
                                 headers={"Accept": "application/json",
                                          "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            status, text = resp.status, resp.read().decode()
    except urllib.error.HTTPError as e:         # 4xx / 5xx raise HTTPError
        status, text = e.code, e.read().decode()
    print(f"{method:<6} {path:<14} -> {status}  {text}")


call("GET", "/students")
call("GET", "/students/101")
call("GET", "/students/999")                     # 404
call("POST", "/students", {"name": "Neha"})      # 201
call("DELETE", "/students")                      # 405
call("GET", "/teachers")                         # 404

server.shutdown()
