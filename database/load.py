
import pandas as pd
import sqlite3
from pathlib import Path


# 1. Define project paths

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "processed" / "incidents.csv"
DATABASE_PATH = BASE_DIR / "database" / "bankops.db"


def load_incidents():

    print("Starting database loading...")

    # 2. Check that the processed file exists
    if not INPUT_PATH.exists():
        raise FileNotFoundError(
            f"Processed file not found: {INPUT_PATH}"
        )

    # 3. Read processed data
    df = pd.read_csv(INPUT_PATH)

    # 4. Connect to SQLite
    connection = sqlite3.connect(DATABASE_PATH)

    try:
        # 5. Load data into the incidents table
        df.to_sql(
            name="incidents",
            con=connection,
            if_exists="replace",
            index=False
        )

        print("Data loaded successfully!")
        print(f"Records inserted: {len(df)}")

        # 6. Verify the inserted records
        cursor = connection.cursor()

        cursor.execute(
            "SELECT COUNT(*) FROM incidents"
        )

        total_records = cursor.fetchone()[0]

        print(f"Records in database: {total_records}")

    finally:
        connection.close()


if __name__ == "__main__":
    load_incidents()
