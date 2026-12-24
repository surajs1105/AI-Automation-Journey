import os, requests
token = os.getenv("ACCESS_TOKEN")
if not token:
    raise SystemExit("Set ACCESS_TOKEN environment variable first.")
url = "https://api.example.com/profile"  # Replace with provider endpoint.
headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}
try:
    r = requests.get(url, headers=headers, timeout=10)
    r.raise_for_status()
    print(r.json())
except requests.exceptions.RequestException as e:
    print("API error:", e)
