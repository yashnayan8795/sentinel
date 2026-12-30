ALTER TABLE sentinel.operation
    ADD COLUMN application_id VARCHAR(64) NOT NULL DEFAULT 'local-app',
    ADD COLUMN environment_id VARCHAR(64) NOT NULL DEFAULT 'local-dev';

ALTER TABLE sentinel.operation
    ADD CONSTRAINT operation_application_id_format CHECK (application_id ~ '^[a-z0-9][a-z0-9_-]{1,63}$'),
    ADD CONSTRAINT operation_environment_id_format CHECK (environment_id ~ '^[a-z0-9][a-z0-9_-]{1,63}$');

CREATE INDEX operation_scope_idx ON sentinel.operation (application_id, environment_id, created_at DESC);
