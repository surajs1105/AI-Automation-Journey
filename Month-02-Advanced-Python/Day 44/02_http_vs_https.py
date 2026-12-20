# Day 44 - HTTP vs HTTPS
from urllib.parse import urlparse

comparison = [
    ("Security",        "No TLS protection", "TLS protection"),
    ("Encryption",      "No",                "Yes, through TLS"),
    ("URL prefix",      "http://",           "https://"),
    ("Default port",    "80",                "443"),
    ("Data protection", "Limited",           "Stronger protection in transit"),
]
print(f"{'Feature':<17}{'HTTP':<22}{'HTTPS'}")
print("-" * 62)
for feature, http, https in comparison:
    print(f"{feature:<17}{http:<22}{https}")

DEFAULT_PORTS = {"http": 80, "https": 443}
for url in ("http://example.com", "https://example.com", "https://example.com:8443/api"):
    parts = urlparse(url)
    port = parts.port or DEFAULT_PORTS[parts.scheme]
    secure = "encrypted with TLS" if parts.scheme == "https" else "NOT encrypted"
    print(f"{url:<32} scheme={parts.scheme:<6} port={port:<5} {secure}")

print("\nHTTPS gives confidentiality, integrity and server authentication (certificates).")
print("It does NOT prove a website is trustworthy: phishing sites can use HTTPS too.")
