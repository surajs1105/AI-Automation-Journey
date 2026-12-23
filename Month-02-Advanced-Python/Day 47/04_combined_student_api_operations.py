"""Day 47 learning program: combine GET, POST, PUT, PATCH and DELETE."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com/posts"

def get_student(student_id):
    response = requests.get(f"{BASE_URL}/{student_id}", timeout=10)
    response.raise_for_status()
    return response.json()

def create_student(data):
    response = requests.post(BASE_URL, json=data, timeout=10)
    response.raise_for_status()
    return response.json()

def replace_student(student_id, data):
    response = requests.put(
        f"{BASE_URL}/{student_id}", json=data, timeout=10
    )
    response.raise_for_status()
    return response.json()

def update_student(student_id, data):
    response = requests.patch(
        f"{BASE_URL}/{student_id}", json=data, timeout=10
    )
    response.raise_for_status()
    return response.json()

def delete_student(student_id):
    response = requests.delete(f"{BASE_URL}/{student_id}", timeout=10)
    response.raise_for_status()
    return response.status_code

try:
    print("GET:", get_student(1))
    print("POST:", create_student({
        "title": "New Student", "body": "Computer Engineering", "userId": 1
    }))
    print("PUT:", replace_student(1, {
        "title": "Replaced Record", "body": "Updated Details", "userId": 1
    }))
    print("PATCH:", update_student(1, {"title": "Partially Updated"}))
    print("DELETE status:", delete_student(1))
except requests.exceptions.RequestException as error:
    print("API Error:", error)
