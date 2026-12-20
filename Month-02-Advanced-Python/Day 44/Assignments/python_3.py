# Python 3: Break down a URL with urllib.parse
from urllib.parse import urlparse, parse_qs

url = "https://api.example.com/students?id=101"
parts = urlparse(url)

print("URL     :", url)
print("Scheme  :", parts.scheme)
print("Hostname:", parts.hostname)
print("Path    :", parts.path)
print("Query   :", parts.query)
print("Query as dict:", parse_qs(parts.query))
print("Port    :", parts.port, "(None -> the default for https is 443)")
