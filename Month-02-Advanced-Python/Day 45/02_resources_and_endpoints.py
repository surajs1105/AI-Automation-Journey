# Day 45 - Resources, base URL and endpoints
BASE_URL = "https://example.com/api"

resources = ["students", "teachers", "books", "courses", "products"]
print("Resources:", ", ".join(resources))


def endpoint(resource, resource_id=None):
    url = f"{BASE_URL}/{resource}"
    return f"{url}/{resource_id}" if resource_id is not None else url


examples = [
    ("/students", "All students", endpoint("students")),
    ("/students/101", "Student with ID 101", endpoint("students", 101)),
    ("/teachers", "All teachers", endpoint("teachers")),
    ("/courses/5", "Course with ID 5", endpoint("courses", 5)),
]
print(f"\n{'Endpoint':<16}{'Purpose':<22}Full URL")
for path, purpose, full in examples:
    print(f"{path:<16}{purpose:<22}{full}")

print("\nBase URL = common starting address | Endpoint = specific resource address")
