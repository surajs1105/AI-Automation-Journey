# Python 1: HTTP methods and their purposes in a dictionary
http_methods = {
    "GET": "Retrieve data",
    "POST": "Submit/create data",
    "PUT": "Replace a resource",
    "PATCH": "Partially update a resource",
    "DELETE": "Remove a resource",
}

for method, purpose in http_methods.items():
    print(f"{method:<7}: {purpose}")
