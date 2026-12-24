import os, requests
key = os.getenv("API_KEY")
if not key:
    raise SystemExit("Set API_KEY environment variable first.")
url = "https://api.example.com/data"  # Replace with provider endpoint.
try:
    r = requests.get(url, headers={"x-api-key": key}, timeout=10)
    r.raise_for_status()
    print(r.json())
except requests.exceptions.RequestException as e:
    print("API error:", e)
