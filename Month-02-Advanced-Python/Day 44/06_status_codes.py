# Day 44 - HTTP status codes and their categories
codes = {
    200: "OK", 201: "Created", 204: "No Content", 301: "Moved Permanently",
    400: "Bad Request", 401: "Unauthorized / Authentication required", 403: "Forbidden",
    404: "Not Found", 405: "Method Not Allowed", 429: "Too Many Requests",
    500: "Internal Server Error", 502: "Bad Gateway", 503: "Service Unavailable",
}


def category(code):
    return {1: "Informational", 2: "Success", 3: "Redirection",
            4: "Client error", 5: "Server error"}.get(code // 100, "Unknown")


for code, meaning in codes.items():
    print(f"{code}  {category(code):<14} {meaning}")

print("\n404 -> the requested student does not exist (client asked for something missing)")
print("201 -> the server successfully created the record")
print("4xx = the request has a problem | 5xx = the server has a problem")
