
import pandas as pd
from pathlib import Path


# 1. Define the input and output paths

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_PATH = BASE_DIR / "data" / "raw" / "incidents.json"
OUTPUT_PATH = BASE_DIR / "data" / "processed" / "incidents.csv"


def transform_incidents():

    print("Starting data transformation...")

    # 2. Load raw data
    df = pd.read_json(INPUT_PATH)

    print(f"Raw records loaded: {len(df)}")

    # 3. Remove duplicate incidents
    df = df.drop_duplicates(subset="incident_id")

    # 4. Clean text columns
    text_columns = [
        "channel",
        "product",
        "category",
        "priority",
        "status",
        "description"
    ]

    for column in text_columns:
        df[column] = df[column].astype("string").str.strip()

    # 5. Convert date columns
    df["created_at"] = pd.to_datetime(
        df["created_at"], errors="coerce"
    )

    df["resolved_at"] = pd.to_datetime(
        df["resolved_at"], errors="coerce"
    )

    # Check that creation dates are valid
    if df["created_at"].isna().any():
        raise ValueError("Some incidents have invalid creation dates.")

    # 6. Convert SLA to numeric values
    df["sla_hours"] = pd.to_numeric(
        df["sla_hours"], errors="coerce"
    )

    if df["sla_hours"].isna().any() or (df["sla_hours"] <= 0).any():
        raise ValueError("Invalid SLA values detected.")

    # 7. Calculate resolution time in hours
    df["resolution_hours"] = (
        df["resolved_at"] - df["created_at"]
    ).dt.total_seconds() / 3600

    # 8. Identify SLA breaches for resolved incidents
    df["sla_breached"] = pd.Series(
        pd.NA, index=df.index, dtype="boolean"
    )

    resolved_mask = df["resolved_at"].notna()

    df.loc[resolved_mask, "sla_breached"] = (
        df.loc[resolved_mask, "resolution_hours"]
        > df.loc[resolved_mask, "sla_hours"]
    )

    # 9. Round resolution time
    df["resolution_hours"] = df["resolution_hours"].round(2)

    # 10. Save processed data
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(OUTPUT_PATH, index=False)

    print("Transformation completed successfully!")
    print(f"Processed records: {len(df)}")
    print(f"Output saved at: {OUTPUT_PATH}")

    return df


if __name__ == "__main__":
    transformed_data = transform_incidents()
    print(transformed_data)
