# Python 2: Five HTTP status codes and their meanings
status_codes = {
    200: "OK",
    201: "Created",
    404: "Not Found",
    500: "Internal Server Error",
    403: "Forbidden",
}

for code, meaning in status_codes.items():
    kind = {2: "success", 4: "client error", 5: "server error"}[code // 100]
    print(f"{code} - {meaning} ({kind})")
