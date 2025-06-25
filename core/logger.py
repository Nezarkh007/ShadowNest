import json
import os
from datetime import datetime

LOG_PATH = "logs/session_01.json"

def log_event(data):
    if not os.path.exists("logs"):
        os.mkdir("logs")

    if os.path.exists(LOG_PATH):
        with open(LOG_PATH, "r") as f:
            existing = json.load(f)
    else:
        existing = []

    existing.append(data)

    with open(LOG_PATH, "w") as f:
        json.dump(existing, f, indent=2)
