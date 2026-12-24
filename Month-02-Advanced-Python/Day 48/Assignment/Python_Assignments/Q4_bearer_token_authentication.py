import os, requests
token=os.getenv("ACCESS_TOKEN")
if not token: raise SystemExit("Set ACCESS_TOKEN environment variable.")
try:
    r=requests.get("https://api.example.com/profile",headers={"Authorization":f"Bearer {token}"},timeout=10)
    r.raise_for_status(); print(r.json())
except requests.exceptions.RequestException as e: print("Request failed:",e)
