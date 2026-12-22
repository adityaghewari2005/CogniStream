
import polars as pl
import os

def load_events():

    file_path = "backend/data/processed/clean_events.parquet"

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    df = pl.read_parquet(file_path)

    print("Available columns:", df.columns)

    # Convert DataFrame into records
    records = df.to_dicts()

    print(f"Successfully prepared {len(records)} records.")

    # ClickHouse connection and insertion
    # Add your ClickHouse client insertion here.

    return records
