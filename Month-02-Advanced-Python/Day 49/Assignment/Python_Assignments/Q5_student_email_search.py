import requests
email = input("Enter user email: ").strip().lower()
try:
    r = requests.get("https://jsonplaceholder.typicode.com/users", timeout=10)
    r.raise_for_status()
    found = [u for u in r.json() if u["email"].lower() == email]
    if found:
        for u in found: print(u["id"], u["name"], u["email"])
    else: print("User not found.")
except requests.exceptions.RequestException as e: print("API Error:", e)
