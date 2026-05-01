from pathlib import Path
import json

DATA_DIR = Path("data")  # data directory to store the issues.json file
DATA_FILE = DATA_DIR / "issues.json"  # data file


def load_data():
    if not DATA_FILE.exists():
        return []
    with open(DATA_FILE, "r") as f:
        content = f.read().strip()
        if not content:
            return []
        return json.loads(content)


def save_data(data):
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)
