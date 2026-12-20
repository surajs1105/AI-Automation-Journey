# Python 5: API request simulator - explains an HTTP method and handles unsupported ones
EXPLANATIONS = {
    "GET": "Retrieves data from the server without changing it. Example: GET /students.",
    "POST": "Submits data to create a new resource. Example: POST /students with a JSON body.",
    "PUT": "Replaces an existing resource with a complete new version. Example: PUT /students/101.",
    "PATCH": "Partially updates a resource: only the changed fields are sent. Example: PATCH /students/101.",
    "DELETE": "Removes a resource. Example: DELETE /students/101.",
}


def simulate(method):
    method = method.strip().upper()
    if method in EXPLANATIONS:
        print(f"{method}: {EXPLANATIONS[method]}")
        return 200
    print(f"{method or '(empty)'}: Method Not Allowed (405). Supported: {', '.join(EXPLANATIONS)}")
    return 405


def main():
    while True:
        method = input("Enter an HTTP method (or 'quit'): ")
        if method.strip().lower() == "quit":
            break
        simulate(method)


if __name__ == "__main__":
    import sys
    if sys.stdin.isatty():
        main()                                   # interactive when run in a terminal
    else:
        for demo in ("get", "Post", "DELETE", "FETCH", ""):
            simulate(demo)
