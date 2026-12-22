# Day 45 - A real REST API on localhost, called with the requests library
# Shows: resources, endpoints, all five methods, path vs query parameters, JSON, status codes.
import json
import re
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

try:
    import requests
except ImportError:
    raise SystemExit("Install requests first:  pip install requests")

STUDENTS = [
    {"id": 101, "name": "Amit", "department": "CO"},
    {"id": 102, "name": "Priya", "department": "CO"},
    {"id": 103, "name": "Rohan", "department": "ME"},
]


class Handler(BaseHTTPRequestHandler):
    def send_json(self, status, payload=None):
        body = b"" if payload is None else json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))
        return json.loads(self.rfile.read(length) or b"{}")

    def find(self, student_id):
        return next((s for s in STUDENTS if s["id"] == student_id), None)

    def route(self):
        path, _, query = self.path.partition("?")
        params = dict(p.split("=") for p in query.split("&") if p)
        match = re.fullmatch(r"/students(?:/(\d+))?", path)
        return match, params

    def do_GET(self):
        match, params = self.route()
        if not match:
            return self.send_json(404, {"error": "Unknown endpoint"})
        if match.group(1):                                           # path parameter
            s = self.find(int(match.group(1)))
            return self.send_json(200, s) if s else self.send_json(404, {"error": "Student not found"})
        result = STUDENTS
        if "department" in params:                                   # query parameter
            result = [s for s in result if s["department"] == params["department"]]
        self.send_json(200, result)

    def do_POST(self):
        match, _ = self.route()
        if not match or match.group(1):
            return self.send_json(404, {"error": "Unknown endpoint"})
        data = self.read_json()
        if "name" not in data:
            return self.send_json(400, {"error": "name is required"})
        new = {"id": max(s["id"] for s in STUDENTS) + 1, **data}
        STUDENTS.append(new)
        self.send_json(201, new)

    def do_PUT(self):                                                # replace the WHOLE record
        match, _ = self.route()
        s = self.find(int(match.group(1))) if match and match.group(1) else None
        if not s:
            return self.send_json(404, {"error": "Student not found"})
        data = self.read_json()
        s.clear()
        s.update({"id": int(match.group(1)), **data})
        self.send_json(200, s)

    def do_PATCH(self):                                              # change only some fields
        match, _ = self.route()
        s = self.find(int(match.group(1))) if match and match.group(1) else None
        if not s:
            return self.send_json(404, {"error": "Student not found"})
        s.update(self.read_json())
        self.send_json(200, s)

    def do_DELETE(self):
        match, _ = self.route()
        s = self.find(int(match.group(1))) if match and match.group(1) else None
        if not s:
            return self.send_json(404, {"error": "Student not found"})
        STUDENTS.remove(s)
        self.send_json(204)

    def log_message(self, *args):
        pass


server = HTTPServer(("127.0.0.1", 0), Handler)
BASE = f"http://127.0.0.1:{server.server_port}"
threading.Thread(target=server.serve_forever, daemon=True).start()


def show(label, response):
    body = response.json() if response.content else "(no content)"
    print(f"{label:<34} -> {response.status_code}  {body}")


show("GET /students", requests.get(f"{BASE}/students"))
show("GET /students/101 (path param)", requests.get(f"{BASE}/students/101"))
show("GET /students?department=CO", requests.get(f"{BASE}/students", params={"department": "CO"}))
show("GET /students/999", requests.get(f"{BASE}/students/999"))
show("POST /students", requests.post(f"{BASE}/students", json={"name": "Neha", "department": "IT"}))
show("POST /students (no name)", requests.post(f"{BASE}/students", json={"department": "IT"}))
show("PUT /students/103 (replace)", requests.put(f"{BASE}/students/103", json={"name": "Rohan K", "department": "CO"}))
show("PATCH /students/103 (email only)", requests.patch(f"{BASE}/students/103", json={"email": "rohan@example.com"}))
show("DELETE /students/102", requests.delete(f"{BASE}/students/102"))
show("GET /students (final)", requests.get(f"{BASE}/students"))

server.shutdown()
