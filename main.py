import argparse
import csv
from pathlib import Path

from db_loader import UserDatabase
from validator import clean_and_validate_row


def ingest_csv(csv_path, db_path):
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"CSV file not found: {csv_path}")

    valid_rows = []
    skipped_invalid = 0

    with path.open(mode="r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            cleaned = clean_and_validate_row(row)
            if cleaned:
                valid_rows.append(cleaned)
            else:
                skipped_invalid += 1

    db = UserDatabase(db_path)
    inserted_count = db.bulk_insert_users(valid_rows)
    duplicates = len(valid_rows) - inserted_count

    print(f"File Processed   : {path.name}")
    print(f"New Users Added  : {inserted_count}")
    print(f"Duplicates Found : {duplicates}")
    print(f"Invalid Rows     : {skipped_invalid}\n")

    print("Current Database Records:")
    for user_id, name, email in db.list_users():
        print(f"  [{user_id}] {name} <{email}>")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Import user records from CSV into SQLite.")
    parser.add_argument("--csv", default="sample_users.csv", help="Path to input CSV file")
    parser.add_argument("--db", default="directory.db", help="Path to SQLite database file")
    args = parser.parse_args()

    ingest_csv(args.csv, args.db)
