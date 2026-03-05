import json
import os
from Classes.user import User

DATA_FILE = "data/database.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []

    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return [User.from_dict(u) for u in data]
    except (json.JSONDecodeError, IOError):
        print("Error loading data. Starting fresh.")
        return []

def save_data(users):
    os.makedirs("data", exist_ok=True)
    try:
        with open(DATA_FILE, "w") as f:
            json.dump([u.to_dict() for u in users], f, indent=4)
    except IOError:
        print("Error saving data.")