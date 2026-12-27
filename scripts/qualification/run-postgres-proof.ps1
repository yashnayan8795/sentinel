param(
    [string]$ContainerName = 'sentinel-m03-postgres',
    [string]$DatabaseName = 'sentinel_qualification',
    [int]$Port = 15432
)

$ErrorActionPreference = 'Stop'
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$javaProject = Join-Path $repoRoot 'qualification\core\java'
$migrationPath = (Join-Path $javaProject 'src\main\resources\db\migration').Replace('\', '/')

$state = docker inspect $ContainerName --format '{{.State.Running}}' 2>$null
if ($LASTEXITCODE -ne 0 -or $state -ne 'true') {
    throw "The named disposable PostgreSQL container '$ContainerName' is not running."
}

$rng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
$bytes = New-Object byte[] 36
$rng.GetBytes($bytes)
$migrationPassword = [Convert]::ToBase64String($bytes)
$rng.GetBytes($bytes)
$runtimePassword = [Convert]::ToBase64String($bytes)
$rng.Dispose()

$sql = @"
DO `$`$ BEGIN IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'sentinel_migrator') THEN EXECUTE 'CREATE ROLE sentinel_migrator'; END IF; END `$`$;
DO `$`$ BEGIN IF NOT EXISTS (SELECT FROM pg_roles WHERE rolname = 'sentinel_runtime') THEN EXECUTE 'CREATE ROLE sentinel_runtime'; END IF; END `$`$;
ALTER ROLE sentinel_migrator WITH LOGIN PASSWORD '$migrationPassword';
ALTER ROLE sentinel_runtime WITH LOGIN PASSWORD '$runtimePassword' NOSUPERUSER NOCREATEDB NOCREATEROLE NOINHERIT;
ALTER ROLE sentinel_migrator SET TimeZone TO 'UTC';
ALTER ROLE sentinel_runtime SET TimeZone TO 'UTC';
GRANT CONNECT ON DATABASE $DatabaseName TO sentinel_migrator, sentinel_runtime;
GRANT CREATE ON DATABASE $DatabaseName TO sentinel_migrator;
CREATE EXTENSION IF NOT EXISTS vector;
CREATE SCHEMA IF NOT EXISTS qualification AUTHORIZATION sentinel_migrator;
ALTER SCHEMA qualification OWNER TO sentinel_migrator;
"@
$sql | docker exec -i $ContainerName psql -v ON_ERROR_STOP=1 -U sentinel_bootstrap -d $DatabaseName
if ($LASTEXITCODE -ne 0) { throw 'Could not create the bounded qualification database roles.' }

$configPath = Join-Path ([IO.Path]::GetTempPath()) ("sentinel-flyway-" + [guid]::NewGuid().ToString('N') + '.conf')
$config = @"
flyway.url=jdbc:postgresql://127.0.0.1:$Port/$DatabaseName
flyway.user=sentinel_migrator
flyway.password=$migrationPassword
flyway.locations=filesystem:$migrationPath
flyway.defaultSchema=qualification
flyway.cleanDisabled=true
"@
[IO.File]::WriteAllText($configPath, $config, [Text.UTF8Encoding]::new($false))

Push-Location $repoRoot
try {
    & (Join-Path $javaProject 'mvnw.cmd') -f (Join-Path $javaProject 'pom.xml') -B -q '-Duser.timezone=UTC' "-Dflyway.configFiles=$configPath" flyway:migrate
    if ($LASTEXITCODE -ne 0) { throw 'The Flyway qualification migration failed.' }

    $env:SENTINEL_DB_URL = "jdbc:postgresql://127.0.0.1:$Port/$DatabaseName"
    $env:SENTINEL_DB_USER = 'sentinel_runtime'
    $env:SENTINEL_DB_PASSWORD = $runtimePassword
    & (Join-Path $javaProject 'mvnw.cmd') -f (Join-Path $javaProject 'pom.xml') -B '-Duser.timezone=UTC' test
    if ($LASTEXITCODE -ne 0) { throw 'The restricted-runtime PostgreSQL persistence proof failed.' }
}
finally {
    Pop-Location
    Remove-Item Env:SENTINEL_DB_URL -ErrorAction SilentlyContinue
    Remove-Item Env:SENTINEL_DB_USER -ErrorAction SilentlyContinue
    Remove-Item Env:SENTINEL_DB_PASSWORD -ErrorAction SilentlyContinue
    if (Test-Path -LiteralPath $configPath) { [IO.File]::Delete($configPath) }
}
