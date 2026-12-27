CREATE SCHEMA IF NOT EXISTS qualification AUTHORIZATION sentinel_migrator;

CREATE TABLE qualification.synthetic_record (
    record_id text PRIMARY KEY,
    summary text NOT NULL CHECK (length(btrim(summary)) > 0),
    created_at timestamptz NOT NULL DEFAULT current_timestamp
);

GRANT USAGE ON SCHEMA qualification TO sentinel_runtime;
GRANT SELECT, INSERT ON TABLE qualification.synthetic_record TO sentinel_runtime;
