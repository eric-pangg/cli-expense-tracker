import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data" # go up 2 times, from project/src/ -> project/ -> then go to project/data
FILE_PATH = DATA_DIR / "data.json" # goes to the file itself.

def save_data(data):
    # Makes the folder first if it doesnt exists yet
    DATA_DIR.mkdir(parents = True, exist_ok = True)
    with open(FILE_PATH, "w", encoding="utf-8") as f: # "w" = write. If a file doesnt exist yet, py will create it. Otherwise, py will overwrite it.
        json.dump(data, f, indent=4)

def load_data():
    if not FILE_PATH.exists():
        return []
    with open(FILE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


