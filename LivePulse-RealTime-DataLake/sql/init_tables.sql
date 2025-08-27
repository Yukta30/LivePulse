-- Postgres schema for curated tables
CREATE TABLE IF NOT EXISTS device_status (
    device_id TEXT PRIMARY KEY,
    last_seen TIMESTAMPTZ,
    is_online BOOLEAN,
    battery REAL,
    last_payload JSONB
);
