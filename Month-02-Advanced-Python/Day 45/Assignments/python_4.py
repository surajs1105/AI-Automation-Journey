# Python 4: Print the status code and response JSON; handle failures with try-except
import os
import requests

url = os.environ.get("POSTS_URL", "https://jsonplaceholder.typicode.com/posts/1")

try:
    response = requests.get(url, timeout=10)
    print("Status code:", response.status_code)
    response.raise_for_status()
    print("Response JSON:", response.json())
except requests.exceptions.Timeout:
    print("The request timed out")
except requests.exceptions.ConnectionError:
    print("Could not connect (check your internet connection)")
except requests.exceptions.HTTPError as error:
    print("The server returned an error status:", error)
except requests.exceptions.JSONDecodeError:
    print("The response was not valid JSON")
except requests.exceptions.RequestException as error:
    print("Request failed:", error)
