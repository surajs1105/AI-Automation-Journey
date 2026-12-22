# Day 46 - Mini-project: Student API Client (save as student_api_client.py)
# The lesson's create_post() stopped before returning; it is completed here.
import os
import requests

BASE_URL = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")


def get_users():
    response = requests.get(
        f"{BASE_URL}/users",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def get_user(user_id):
    response = requests.get(
        f"{BASE_URL}/users/{user_id}",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def create_post(title, body, user_id):
    data = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    response = requests.post(
        f"{BASE_URL}/posts",
        json=data,
        timeout=10
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    try:
        users = get_users()
        print("Users:", [u["name"] for u in users[:3]], "...")
        print("User 1:", get_user(1)["name"])
        print("Created:", create_post("Hello", "My first post", 1))
    except requests.exceptions.RequestException as e:
        print("Error:", e)
