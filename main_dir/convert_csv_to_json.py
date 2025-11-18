from utils.csv_reader import read_csv
from utils.csv2json import csv_to_json


if __name__ == "__main__":
    print(
        """
        ########################################################################
        ## This code should only be executed once when converting csv to json ##
        ########################################################################
        """
    )

    # Initial prompt; could be empty or wrong — functions will handle retries.
    csv_path = input("Enter or paste the path to your CSV file (or press Enter to be prompted): ").strip().replace(" ",
                                                                                                                   "")

    # Step 1: Read CSV and print summary. It returns the actual path used.
    columns, rows, used_csv_path = read_csv(csv_path)
    if not used_csv_path:
        print("Aborting due to invalid CSV path.")
        exit(1)

    # Step 2: Convert to JSON using the corrected path returned by read_csv
    # You may provide json_path=None so csv_to_json decides the output path automatically
    data, csv_used_by_converter, json_path = csv_to_json(used_csv_path, json_path=None)
    if not csv_used_by_converter:
        print("Conversion failed. Aborting.")
        exit(1)
