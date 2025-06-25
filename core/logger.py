import json
import os
from datetime import datetime

class Logger:
    def __init__(self):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        self.log_path = f"logs/session_{timestamp}.json"
        self.events = []

        if not os.path.exists("logs"):
            os.mkdir("logs")

    def log_event(self, data):
        self.events.append(data)
        with open(self.log_path, "w") as f:
            json.dump(self.events, f, indent=2)

    def get_log_path(self):
        return self.log_path
