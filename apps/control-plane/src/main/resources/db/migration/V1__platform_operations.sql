CREATE TABLE sentinel.operation (
    operation_id UUID PRIMARY KEY,
    idempotency_key VARCHAR(128) NOT NULL UNIQUE,
    request_fingerprint CHAR(64) NOT NULL,
    operation_type VARCHAR(40) NOT NULL CHECK (operation_type = 'platform-check'),
    operation_target VARCHAR(80) NOT NULL CHECK (operation_target IN ('control-plane', 'intelligence-runtime')),
    state VARCHAR(16) NOT NULL CHECK (state IN ('QUEUED', 'RUNNING', 'SUCCEEDED', 'FAILED', 'UNKNOWN')),
    attempt_count INTEGER NOT NULL DEFAULT 0 CHECK (attempt_count >= 0),
    max_attempts INTEGER NOT NULL DEFAULT 3 CHECK (max_attempts BETWEEN 1 AND 5),
    fencing_token BIGINT NOT NULL DEFAULT 0 CHECK (fencing_token >= 0),
    lease_owner VARCHAR(100),
    lease_until TIMESTAMPTZ,
    result_code VARCHAR(40),
    created_at TIMESTAMPTZ NOT NULL DEFAULT clock_timestamp(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT clock_timestamp(),
    CHECK ((state = 'RUNNING' AND lease_owner IS NOT NULL AND lease_until IS NOT NULL)
        OR (state <> 'RUNNING' AND lease_owner IS NULL AND lease_until IS NULL))
);

CREATE INDEX operation_claim_idx ON sentinel.operation (created_at, operation_id)
    WHERE state IN ('QUEUED', 'RUNNING');

CREATE TABLE sentinel.operation_attempt (
    operation_id UUID NOT NULL REFERENCES sentinel.operation(operation_id),
    attempt_number INTEGER NOT NULL CHECK (attempt_number > 0),
    fencing_token BIGINT NOT NULL CHECK (fencing_token > 0),
    worker_id VARCHAR(100) NOT NULL,
    state VARCHAR(16) NOT NULL CHECK (state IN ('RUNNING', 'SUCCEEDED', 'FAILED', 'UNKNOWN', 'FENCED')),
    started_at TIMESTAMPTZ NOT NULL DEFAULT clock_timestamp(),
    completed_at TIMESTAMPTZ,
    error_code VARCHAR(40),
    PRIMARY KEY (operation_id, attempt_number),
    UNIQUE (operation_id, fencing_token)
);

CREATE TABLE sentinel.audit_event (
    event_id BIGSERIAL PRIMARY KEY,
    event_type VARCHAR(48) NOT NULL,
    actor_id VARCHAR(160) NOT NULL,
    operation_id UUID REFERENCES sentinel.operation(operation_id),
    correlation_id UUID NOT NULL,
    occurred_at TIMESTAMPTZ NOT NULL DEFAULT clock_timestamp(),
    details JSONB NOT NULL DEFAULT '{}'::jsonb
);

REVOKE ALL ON TABLE sentinel.audit_event FROM sentinel_runtime;
GRANT SELECT, INSERT ON TABLE sentinel.audit_event TO sentinel_runtime;
GRANT USAGE, SELECT ON SEQUENCE sentinel.audit_event_event_id_seq TO sentinel_runtime;
