# utils/file_ops.py
import json
import os

def load_data(filepath):
    if not os.path.exists(filepath):
        return {"students": []}
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("Error: Corrupted JSON file, returning empty data.")
        return {"students": []}

def save_data(filepath, data):
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
