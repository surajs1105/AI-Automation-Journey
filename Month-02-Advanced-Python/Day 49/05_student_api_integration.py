import requests
BASE = "https://jsonplaceholder.typicode.com"
def all_users():
    try:
        r = requests.get(f"{BASE}/users", timeout=10); r.raise_for_status()
        for u in r.json(): print(u["id"], u["name"], u["email"])
    except requests.exceptions.RequestException as e: print("API Error:", e)
def by_id(uid):
    try:
        r = requests.get(f"{BASE}/users/{uid}", timeout=10); r.raise_for_status()
        u = r.json(); print(u["name"], u["email"])
    except requests.exceptions.RequestException as e: print("API Error:", e)
def by_email(email):
    try:
        r = requests.get(f"{BASE}/users", timeout=10); r.raise_for_status()
        found = [u for u in r.json() if u["email"].lower() == email.lower()]
        for u in found: print(u["id"], u["name"], u["email"])
        if not found: print("User not found.")
    except requests.exceptions.RequestException as e: print("API Error:", e)
while True:
    print("\n1. Display all users\n2. Search by ID\n3. Search by email\n4. Exit")
    c = input("Choice: ")
    if c == "1": all_users()
    elif c == "2":
        try: by_id(int(input("User ID: ")))
        except ValueError: print("Enter a valid integer.")
    elif c == "3": by_email(input("Email: ").strip())
    elif c == "4": break
    else: print("Invalid choice.")
