import json
import os

from models import Event


def load_events(file_path):
    if not os.path.exists(file_path):
        return []

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        return [Event.from_dict(item) for item in data]

    except (json.JSONDecodeError, KeyError, TypeError):
        print("Warning: Could not read saved event data.")
        return []


def save_events(events, file_path):
    folder = os.path.dirname(file_path)

    os.makedirs(folder, exist_ok=True)

    data = [event.to_dict() for event in events]

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)