# Day 45 - What is an API? What is REST?
# API  = Application Programming Interface: how two programs talk to each other.
# REST = Representational State Transfer: a style for designing web APIs.

rest_principles = {
    "Uses HTTP": "requests and responses travel over HTTP/HTTPS",
    "Resources": "information is organised as resources (students, teachers, books...)",
    "URLs": "every resource is identified by a URL",
    "HTTP methods": "GET, POST, PUT, PATCH, DELETE say what to do with the resource",
    "JSON": "data is commonly exchanged as JSON",
    "Stateless": "each request carries everything the server needs to process it",
}
for name, meaning in rest_principles.items():
    print(f"{name:<13}: {meaning}")

print("\nWeather app flow:")
steps = [
    "1. You select Kolhapur in the app",
    "2. The app sends a request to the weather server",
    "3. The server processes the request",
    "4. The server sends back weather data (JSON)",
    "5. The app displays the temperature",
]
print("\n".join(steps))
