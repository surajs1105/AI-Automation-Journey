# Day 44 - Headers carry extra information about a request or response
import os

headers = {
    "Content-Type": "application/json",
    "Accept": "application/json",
    "User-Agent": "ascend365-demo/1.0",
}

# Never hard-code or share real tokens. Read them from an environment variable instead.
token = os.environ.get("API_TOKEN", "YOUR_TOKEN")
headers["Authorization"] = f"Bearer {token}"


def masked(h):                                  # safe to print: hide secrets
    return {k: ("Bearer ****" if k == "Authorization" else v) for k, v in h.items()}


purposes = {
    "Content-Type": "Format of the message body",
    "Accept": "Response formats the client can accept",
    "Authorization": "Credentials or authorization information",
    "User-Agent": "Identifies the client software",
}
for key, value in masked(headers).items():
    print(f"{key:<14}: {value:<22} <- {purposes[key]}")
