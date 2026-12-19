
CREATE DATABASE IF NOT EXISTS cognistream;

CREATE TABLE IF NOT EXISTS cognistream.developer_events
(
    event_id String,
    developer_id String,
    team String,
    source LowCardinality(String),
    event_type String,
    timestamp DateTime64(3, 'UTC')
)
ENGINE = MergeTree()
PARTITION BY toYYYYMM(timestamp)
ORDER BY (team, developer_id, timestamp);
