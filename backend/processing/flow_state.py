
import polars as pl


def calculate_flow_sessions(input_file):

    df = pl.read_parquet(input_file)

    ide = (
        df.filter(
            (pl.col("source") == "vscode") &
            (pl.col("event_type") == "coding")
        )
        .sort(["developer_id", "timestamp"])
    )

    ide = ide.with_columns(
        pl.col("timestamp")
        .diff()
        .over("developer_id")
        .dt.total_minutes()
        .alias("gap_minutes")
    )

    ide = ide.with_columns(
        (
            pl.col("gap_minutes").is_null() |
            (pl.col("gap_minutes") > 15)
        ).cast(pl.Int64).alias("new_session")
    )

    ide = ide.with_columns(
        pl.col("new_session")
        .cum_sum()
        .over("developer_id")
        .alias("session_id")
    )

    sessions = (
        ide.group_by(["developer_id", "session_id"])
        .agg([
            pl.col("timestamp").min().alias("start_time"),
            pl.col("timestamp").max().alias("end_time"),
            pl.len().alias("event_count")
        ])
        .with_columns(
            (
                pl.col("end_time") -
                pl.col("start_time")
            ).dt.total_minutes().alias("duration_minutes")
        )
        .with_columns(
            pl.when(pl.col("duration_minutes") >= 90)
            .then(pl.lit("Deep Flow"))
            .when(pl.col("duration_minutes") >= 30)
            .then(pl.lit("Moderate Focus"))
            .otherwise(pl.lit("Short Activity"))
            .alias("flow_category")
        )
    )

    sessions.write_parquet(
        "backend/data/processed/flow_sessions.parquet"
    )

    return sessions


if __name__ == "__main__":
    result = calculate_flow_sessions(
        "backend/data/processed/clean_events.parquet"
    )

    print(result)
