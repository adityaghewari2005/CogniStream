
import polars as pl


def calculate_context_switches(input_file):

    df = pl.read_parquet(input_file)

    df = df.sort(["developer_id", "timestamp"])

    df = df.with_columns(
        pl.col("source")
        .shift(1)
        .over("developer_id")
        .alias("previous_source")
    )

    switches = df.filter(
        pl.col("previous_source").is_not_null() &
        (pl.col("source") != pl.col("previous_source"))
    )

    summary = (
        switches.group_by([
            "developer_id",
            "previous_source",
            "source"
        ])
        .agg(
            pl.len().alias("switch_count")
        )
        .sort("switch_count", descending=True)
    )

    summary.write_parquet(
        "backend/data/processed/context_switches.parquet"
    )

    return summary


if __name__ == "__main__":
    result = calculate_context_switches(
        "backend/data/processed/clean_events.parquet"
    )

    print(result)
