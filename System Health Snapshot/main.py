import json
import os
import sys
from datetime import datetime
from pathlib import Path

from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config

COLOURS = {"OK": "\033[92m", "WARN": "\033[93m", "FAIL": "\033[91m"}
RESET = "\033[0m"
HISTORY_FILE = Path(__file__).with_name("history.json")
MAX_RUNS = 50


def build_checks(config):
    checks = []
    for folder in config["folders"]:
        checks.append(DiskSpaceCheck(folder, config["min_free_percent"]))
        checks.append(FolderSizeCheck(folder, config["max_folder_mb"]))
        checks.append(LargeFileCheck(folder, config["max_file_mb"]))
    return checks


def load_history():
    try:
        with open(HISTORY_FILE, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_run(results):
    history = load_history()
    history.append({"time": datetime.now().isoformat(timespec="seconds"), "results": results})
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(history[-MAX_RUNS:], file, indent=2)


def print_summary():
    history = load_history()
    failures = {}
    for run in history:
        for r in run["results"]:
            failures.setdefault(r["name"], 0)
            if r["status"] == "FAIL":
                failures[r["name"]] += 1

    print(f"Failures in the last {len(history)} runs:")
    for name, count in failures.items():
        print(f"  {name}: {count}")


def main():
    os.system("")  # enables ANSI colours on Windows
    if "--summary" in sys.argv:
        print_summary()
        return

    results = []
    for check in build_checks(load_config()):
        r = check.run()
        results.append(r)
        print(f"{COLOURS[r['status']]}[{r['status']}]{RESET} {r['name']}: {r['detail']}")
    save_run(results)


if __name__ == "__main__":
    main()
