ALTER TABLE sentinel.audit_event
    ADD COLUMN application_id VARCHAR(64),
    ADD COLUMN environment_id VARCHAR(64),
    ADD COLUMN requested_action VARCHAR(80) NOT NULL DEFAULT 'unspecified',
    ADD COLUMN authorization_decision VARCHAR(16) NOT NULL DEFAULT 'allowed'
        CHECK (authorization_decision IN ('allowed', 'denied')),
    ADD COLUMN outcome_code VARCHAR(48),
    ADD COLUMN revision_reference VARCHAR(128),
    ADD COLUMN grant_reference VARCHAR(128);

CREATE INDEX audit_scope_time_idx ON sentinel.audit_event (application_id, environment_id, occurred_at DESC, event_id DESC);

REVOKE UPDATE, DELETE, TRUNCATE ON TABLE sentinel.audit_event FROM sentinel_runtime;
