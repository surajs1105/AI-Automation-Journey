# Day 44 - What is an API? Two programs talking through agreed rules
# A pretend weather API: you send a city, you get JSON back.
import json


def weather_api(city):
    data = {"pune": 28, "kolhapur": 30, "mumbai": 32}
    if city.lower() in data:
        return 200, json.dumps({"city": city, "temperature_c": data[city.lower()]})
    return 404, json.dumps({"error": "City not found"})


for city in ("Kolhapur", "Atlantis"):
    status, body = weather_api(city)
    print(f"Request: GET /weather?city={city} -> {status}")
    payload = json.loads(body)
    if status == 200:
        print(f"Your app displays: {payload['temperature_c']}°C")
    else:
        print("Your app displays an error:", payload["error"])
