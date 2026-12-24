import requests
BASE = "https://jsonplaceholder.typicode.com"
def get_all_students():
    try:
        r = requests.get(f"{BASE}/users", timeout=10)
        r.raise_for_status()
        for s in r.json():
            print(s["id"], s["name"], s["email"])
    except requests.exceptions.RequestException as e:
        print("API error:", e)
def get_student_by_id(sid):
    try:
        r = requests.get(f"{BASE}/users/{sid}", timeout=10)
        r.raise_for_status()
        s = r.json()
        print("Name:", s["name"], "\nEmail:", s["email"], "\nCity:", s["address"]["city"])
    except requests.exceptions.HTTPError:
        print("Student not found or request failed.")
    except requests.exceptions.RequestException as e:
        print("Connection error:", e)
while True:
    print("\n1. Display all students\n2. Search by ID\n3. Exit")
    choice = input("Choice: ")
    if choice == "1": get_all_students()
    elif choice == "2":
        try: get_student_by_id(int(input("Student ID: ")))
        except ValueError: print("Enter a valid number.")
    elif choice == "3": break
    else: print("Invalid choice.")
