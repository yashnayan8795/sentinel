#!/usr/bin/env bash
set -euo pipefail

psql --username "$POSTGRES_USER" --dbname "$POSTGRES_DB" \
  --set=migration_password="$SENTINEL_MIGRATION_PASSWORD" \
  --set=runtime_password="$SENTINEL_RUNTIME_PASSWORD" <<'SQL'
SELECT format('CREATE ROLE sentinel_migrator LOGIN PASSWORD %L', :'migration_password') \gexec
SELECT format('CREATE ROLE sentinel_runtime LOGIN PASSWORD %L', :'runtime_password') \gexec
CREATE SCHEMA sentinel AUTHORIZATION sentinel_migrator;
GRANT CONNECT ON DATABASE sentinel TO sentinel_migrator, sentinel_runtime;
GRANT USAGE ON SCHEMA sentinel TO sentinel_runtime;
ALTER DEFAULT PRIVILEGES FOR ROLE sentinel_migrator IN SCHEMA sentinel
  GRANT SELECT, INSERT, UPDATE, DELETE ON TABLES TO sentinel_runtime;
ALTER DEFAULT PRIVILEGES FOR ROLE sentinel_migrator IN SCHEMA sentinel
  GRANT USAGE, SELECT ON SEQUENCES TO sentinel_runtime;
SQL

unset SENTINEL_MIGRATION_PASSWORD SENTINEL_RUNTIME_PASSWORD
