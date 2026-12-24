import requests
email=input("Enter email: ").strip().lower()
try:
    r=requests.get("https://jsonplaceholder.typicode.com/users",timeout=10)
    r.raise_for_status()
    found=[u for u in r.json() if u["email"].lower()==email]
    if found:
        for u in found: print("ID:",u["id"],"Name:",u["name"],"Email:",u["email"])
    else: print("No student found.")
except requests.exceptions.RequestException as e: print("API error:",e)
