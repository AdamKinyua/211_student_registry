import csv
import json
import os

def csv_to_json(csv_path=None, json_path=None, max_attempts=5):
    """
    Converts CSV file to JSON with clean handling of missing and numeric values.
    If csv_path is missing/invalid, prompts up to max_attempts times.
    Returns: (data_list, used_csv_path, used_json_path) on success, or (None, None, None) on failure.
    """
    attempt = 0
    while attempt < max_attempts:
        if not csv_path or not os.path.exists(csv_path):
            prompt = f"Enter or paste a valid path to your CSV file (attempt {attempt+1}/{max_attempts}): "
            csv_path = input(prompt).strip().replace(" ", "")

        if os.path.exists(csv_path):
            # Default JSON path if not provided
            if not json_path:
                # if csv_path has no .csv extension, just append .json
                if csv_path.lower().endswith(".csv"):
                    json_path = csv_path[:-4] + ".json"
                else:
                    json_path = csv_path + ".json"

            data = []
            with open(csv_path, mode='r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    clean_row = {}
                    for key, value in row.items():
                        if value == "" or value is None:
                            clean_row[key] = None
                        else:
                            try:
                                clean_row[key] = float(value)
                            except ValueError:
                                clean_row[key] = value.strip()
                    data.append(clean_row)

            os.makedirs(os.path.dirname(json_path) or ".", exist_ok=True)
            with open(json_path, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=4, ensure_ascii=False)

            print(f"\n✅ Successfully written {len(data)} student records to '{json_path}'")
            return data, csv_path, json_path

        attempt += 1
        print(f"❌ File not found: {csv_path}")

    print("\n🚫 Maximum attempts reached. Exiting.")
    return None, None, None
