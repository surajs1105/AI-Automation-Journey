# Python 4: Handle HTTP errors and request timeouts
import os
import requests

BASE = os.environ.get("API_BASE", "https://jsonplaceholder.typicode.com")


def safe_get(url, timeout=10):
    """GET a URL and return its JSON, or None with a clear message."""
    try:
        response = requests.get(url, timeout=timeout)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.HTTPError as e:
        code = e.response.status_code
        meaning = {400: "Bad Request", 401: "Unauthorized", 403: "Forbidden",
                   404: "Not Found", 429: "Too Many Requests"}.get(code, "HTTP error")
        print(f"HTTP error {code} ({meaning}) for {url}")
    except requests.exceptions.Timeout:
        print(f"Request timed out after {timeout} seconds: {url}")
    except requests.exceptions.ConnectionError:
        print(f"Could not connect to the server: {url}")
    except requests.exceptions.JSONDecodeError:
        print(f"The response was not valid JSON: {url}")
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
    return None


print("1) valid  :", "OK" if safe_get(f"{BASE}/users/1") else "failed")
print("2) missing:", safe_get(f"{BASE}/users/9999"))          # 404
print("3) timeout:", safe_get(f"{BASE}/users", timeout=0.001))
print("4) no server:", safe_get("http://127.0.0.1:9/users", timeout=2))   # nothing listens on port 9
