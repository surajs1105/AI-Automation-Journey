# Python 5: Student API Client with a menu - all users, one user, create a test post
import os
import sys
import requests

BASE_URL = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")


def get_users():
    response = requests.get(f"{BASE_URL}/users", timeout=10)
    response.raise_for_status()
    return response.json()


def get_user(user_id):
    response = requests.get(f"{BASE_URL}/users/{user_id}", timeout=10)
    response.raise_for_status()
    return response.json()


def create_post(title, body, user_id):
    response = requests.post(f"{BASE_URL}/posts",
                             json={"title": title, "body": body, "userId": user_id}, timeout=10)
    response.raise_for_status()
    return response.json()


def show_all():
    for user in get_users():
        print(f"{user['id']:>2}. {user['name']:<26} {user['email']}")


def show_one(text):
    try:
        user_id = int(text)
    except ValueError:
        print("Please enter a numeric user ID")
        return
    user = get_user(user_id)
    print(f"{user['name']} <{user['email']}>")


def run(action):
    """Run an action and report network problems instead of crashing."""
    try:
        action()
    except requests.exceptions.HTTPError as e:
        print("HTTP error:", e.response.status_code)
    except requests.exceptions.RequestException as e:
        print("Request failed:", type(e).__name__)


def main():
    while True:
        print("\n1. Fetch all users\n2. Fetch one user\n3. Create a test post\n4. Exit")
        choice = input("Choose: ")
        if choice == "1":
            run(show_all)
        elif choice == "2":
            text = input("User ID: ")
            run(lambda: show_one(text))
        elif choice == "3":
            title = input("Title: ")
            body = input("Body: ")
            run(lambda: print("Created:", create_post(title, body, 1)))
        elif choice == "4":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    if sys.stdin.isatty():
        main()
    else:                                    # non-interactive demo
        run(show_all)
        run(lambda: show_one("1"))
        run(lambda: show_one("9999"))
        run(lambda: print("Created:", create_post("Test", "Body", 1)))
