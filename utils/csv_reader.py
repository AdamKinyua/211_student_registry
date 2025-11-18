import csv
import os

def read_csv(csv_path=None, max_attempts=5):
    """
    Reads a CSV file, prints its columns and number of student rows.
    If csv_path is missing/invalid, prompts up to max_attempts times.
    Returns: (columns, rows, used_csv_path) on success, or (None, None, None) on failure.
    """
    attempt = 0
    while attempt < max_attempts:
        # If no path given or path doesn't exist, prompt user
        if not csv_path or not os.path.exists(csv_path):
            prompt = f"Enter or paste a valid path to your CSV file (attempt {attempt+1}/{max_attempts}): "
            csv_path = input(prompt).strip().replace(" ", "")

        if os.path.exists(csv_path):
            with open(csv_path, mode='r', encoding='utf-8-sig') as file:
                reader = csv.DictReader(file)
                columns = reader.fieldnames or []
                rows = list(reader)

            print("\n✅ Columns in the CSV:")
            for col in columns:
                print("-", col)

            print(f"\n📊 Total number of student rows: {len(rows)}")
            return columns, rows, csv_path

        attempt += 1
        print(f"❌ File not found: {csv_path}")

    print("\n🚫 Maximum attempts reached. Exiting.")
    return None, None, None
