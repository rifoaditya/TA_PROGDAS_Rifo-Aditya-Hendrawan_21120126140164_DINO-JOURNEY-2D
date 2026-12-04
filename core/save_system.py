import json
import os
from settings import ROOT

SAVE_PATH = os.path.join(ROOT, "save.json")

def load_high_score():
    try:
        with open(SAVE_PATH, "r", encoding="utf-8") as file:
            return int(json.load(file).get("high", 0))
    except (OSError, ValueError, TypeError, json.JSONDecodeError):
        return 0

def save_high_score(high_score):
    try:
        with open(SAVE_PATH, "w", encoding="utf-8") as file:
            json.dump({"high": int(high_score)}, file)
    except OSError:
        pass
