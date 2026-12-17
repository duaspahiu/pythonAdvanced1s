
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATABASE_FILE = BASE_DIR / "robots.json"


def read_robots():
    if not DATABASE_FILE.exists():
        return {"robots": []}

    with open(DATABASE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_robots(data):
    with open(DATABASE_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)