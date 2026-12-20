# Day 44 - Anatomy of a URL
from urllib.parse import urlparse, parse_qs

url = "https://api.example.com/students?id=101"
parts = urlparse(url)

print(f"{'Component':<18}{'Value':<18}Meaning")
print(f"{'Protocol (scheme)':<18}{parts.scheme:<18}Communication protocol")
print(f"{'Domain (hostname)':<18}{parts.hostname:<18}Server address")
print(f"{'Path':<18}{parts.path:<18}Requested resource")
print(f"{'Query':<18}{parts.query:<18}Additional request information")
print("Query as a dict   :", parse_qs(parts.query))

# More parameters
more = urlparse("https://api.example.com/students?branch=CSE&sem=3&sem=4")
print(parse_qs(more.query))                 # values are lists
