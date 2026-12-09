# Day 33 - Real-world AI automation example: loading a configuration file
import json
import os
import tempfile


def load_config(filename):
    try:
        with open(filename, "r") as file:        # file is closed automatically
            data = json.load(file)
        return data
    except FileNotFoundError:
        print("Configuration file not found")
    except json.JSONDecodeError:
        print("Invalid JSON format")
    finally:
        print("Configuration loading process finished")


with tempfile.TemporaryDirectory() as tmp:
    good = os.path.join(tmp, "config.json")
    bad = os.path.join(tmp, "broken.json")
    with open(good, "w") as f:
        json.dump({"api_url": "https://example.com", "timeout": 30}, f)
    with open(bad, "w") as f:
        f.write("{ this is not valid json ")

    print("1) valid file  :", load_config(good))
    print("2) missing file:", load_config(os.path.join(tmp, "missing.json")))
    print("3) broken JSON :", load_config(bad))
