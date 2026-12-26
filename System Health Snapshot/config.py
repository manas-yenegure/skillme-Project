import json
from pathlib import Path

CONFIG_FILE = Path(__file__).with_name("config.json")


def load_config():
    with open(CONFIG_FILE, encoding="utf-8") as file:
        return json.load(file)
