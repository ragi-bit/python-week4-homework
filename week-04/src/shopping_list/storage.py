import json
import os

FILE = "shopping.json"


def load_list():
    if not os.path.exists(FILE):
        return []

    with open(FILE, "r") as f:
        return json.load(f)


def save_list(items):
    with open(FILE, "w") as f:
        json.dump(items, f, indent=2)