import json
import os

CONFIG_FILE = "config.json"


def load_config():
    if not os.path.exists(CONFIG_FILE):
        return {
            "min_free_percent": 20,
            "max_folder_mb": 500,
            "folders_to_watch": ["."]
        }

    with open(CONFIG_FILE, "r") as file:
        return json.load(file)