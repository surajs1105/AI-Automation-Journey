# Python 1: Five REST API HTTP methods and their purposes
rest_methods = {
    "GET": "Read data (retrieve resources)",
    "POST": "Create data (add a new resource)",
    "PUT": "Replace a resource with a complete new version",
    "PATCH": "Partially update selected fields of a resource",
    "DELETE": "Delete a resource",
}

for method, purpose in rest_methods.items():
    print(f"{method:<7}: {purpose}")
