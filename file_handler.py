import json
import os

FILE_NAME = "employees.json"

# Load Data
def load_data():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w") as file:
            json.dump([], file, indent=4)

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except json.JSONDecodeError:
        return []

# Save Data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)