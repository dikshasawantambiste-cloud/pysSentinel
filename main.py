import json
import os
import sys
from datetime import datetime

from config import load_config
from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
HISTORY_FILE = "history.json"


def save_history(results):
    history = []

    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as file:
                history = json.load(file)
        except json.JSONDecodeError:
            history = []

    history.append({
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    })

    history = history[-50:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def show_summary():
    if not os.path.exists(HISTORY_FILE):
        print("No history available yet.")
        return

    with open(HISTORY_FILE, "r") as file:
        history = json.load(file)

    failure_counts = {}

    for run in history:
        for result in run["results"]:
            name = result["name"]

            if name not in failure_counts:
                failure_counts[name] = 0

            if result["status"] == "FAIL":
                failure_counts[name] += 1

    print("\nFailure Summary")

    for name, count in failure_counts.items():
        print(f"{name}: {count} failures")


def main():
    os.system("")

    if "--summary" in sys.argv:
        show_summary()
        return

    config = load_config()

    checks = [
    DiskSpaceCheck(
        ".",
        config["min_free_percent"]
    ),
    FolderSizeCheck(
        ".",
        config["max_folder_mb"]
    ),
    LargeFileCheck(
        ".",
        100
    )
]
    results = []

    colors = {
        "OK": "\033[92m",
        "WARN": "\033[93m",
        "FAIL": "\033[91m"
    }

    for check in checks:
        result = check.run()
        results.append(result)

        color = colors.get(result["status"], "")
        reset = "\033[0m"

        print(
            f'{color}[{result["status"]}] '
            f'{result["name"]}: {result["detail"]}{reset}'
        )

    save_history(results)


if __name__ == "__main__":
    main()