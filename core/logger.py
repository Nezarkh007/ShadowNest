
# core/logger.py

# Day 3: Logging User Actions

import json

def log_command(timestamp, cmd, cwd, response, log_file="logs/session_01.json"):
    log_entry = {
        "timestamp": timestamp,
        "cmd": cmd,
        "cwd": cwd,
        "response": response
    }
    with open(log_file, "a") as f:
        json.dump(log_entry, f)
        f.write("\n")


