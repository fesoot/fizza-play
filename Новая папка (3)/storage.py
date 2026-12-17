"""Working with JSON files."""
import json
import os

from config import FILE_USERS, FILE_COMPUTERS, FILE_HISTORY, COMPUTERS

# A key that must exist in the first record of each file.
# If it is missing, the file has an old format and is recreated.
REQUIRED_KEY = {FILE_USERS: "password", FILE_COMPUTERS: "zone", FILE_HISTORY: "player"}


def load_file(filename, default):
    if not os.path.exists(filename):
        return default
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def save_file(filename, data):
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


def init_storage():
    # Remove broken files and files in the old format
    for filename in [FILE_USERS, FILE_COMPUTERS, FILE_HISTORY]:
        if not os.path.exists(filename):
            continue
        try:
            data = load_file(filename, None)
            if data:
                first = list(data.values())[0] if isinstance(data, dict) else data[0]
                if REQUIRED_KEY[filename] not in first:
                    os.remove(filename)
        except (ValueError, TypeError, OSError):
            os.remove(filename)

    if not os.path.exists(FILE_COMPUTERS):
        all_pcs = {}
        for zone, pc_list in COMPUTERS.items():
            for pc in pc_list:
                all_pcs[pc] = {"zone": zone, "busy": False, "player": None,
                               "start": None, "end": None}
        save_file(FILE_COMPUTERS, all_pcs)

    if not os.path.exists(FILE_USERS):
        save_file(FILE_USERS, {})
    if not os.path.exists(FILE_HISTORY):
        save_file(FILE_HISTORY, [])
