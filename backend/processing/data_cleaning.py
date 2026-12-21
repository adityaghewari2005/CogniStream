
import polars as pl
import os

def clean_events(events, output_file="backend/data/processed/clean_events.parquet"):

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Create DataFrame from event dictionaries
    df = pl.DataFrame(events)

    # Remove duplicate records
    df = df.unique()

    # Remove null rows
    df = df.drop_nulls()

    # Save cleaned data
    df.write_parquet(output_file)

    print("Cleaned columns:", df.columns)
    print(f"Cleaned {df.height} events.")
    print(f"Saved cleaned data to: {output_file}")

    return df
