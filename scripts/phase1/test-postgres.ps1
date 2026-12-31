$ErrorActionPreference = 'Stop'

$repositoryRoot = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
$envFile = Join-Path $repositoryRoot 'infrastructure\compose\.env'
if (-not (Test-Path -LiteralPath $envFile)) { throw 'Copy infrastructure/compose/.env.example to .env and set local random development passwords first.' }

$values = @{}
foreach ($line in Get-Content -LiteralPath $envFile) {
    if ($line -match '^([A-Z0-9_]+)=(.*)$') { $values[$Matches[1]] = $Matches[2] }
}
$portProbe = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Loopback, 0)
$portProbe.Start()
$integrationPort = ([System.Net.IPEndPoint]$portProbe.LocalEndpoint).Port
$portProbe.Stop()
$projectName = 'sentinel-it-' + [Guid]::NewGuid().ToString('N').Substring(0, 10)
foreach ($name in @('SENTINEL_KEYCLOAK_ADMIN','SENTINEL_KEYCLOAK_ADMIN_PASSWORD')) {
    if (-not $values.ContainsKey($name)) {
        $value = if ($name -eq 'SENTINEL_KEYCLOAK_ADMIN') { 'sentinel-dev-admin' } else { [Guid]::NewGuid().ToString('N') + [Guid]::NewGuid().ToString('N') }
        Add-Content -LiteralPath $envFile -Value "$name=$value"
        $values[$name] = $value
    }
}

$names = @('SENTINEL_BOOTSTRAP_PASSWORD','SENTINEL_MIGRATION_PASSWORD','SENTINEL_RUNTIME_PASSWORD','SENTINEL_PG_PORT','SENTINEL_DB_URL','SENTINEL_DB_USER','SENTINEL_DB_PASSWORD','SENTINEL_MIGRATION_DB_USER','SENTINEL_MIGRATION_DB_PASSWORD','SENTINEL_RUN_POSTGRES_INTEGRATION','SENTINEL_EXPECTED_RESTART_ID','JAVA_TOOL_OPTIONS')
$previous = @{}
foreach ($name in $names) { $previous[$name] = [Environment]::GetEnvironmentVariable($name, 'Process') }

try {
    $env:SENTINEL_BOOTSTRAP_PASSWORD = $values['SENTINEL_BOOTSTRAP_PASSWORD']
    $env:SENTINEL_MIGRATION_PASSWORD = $values['SENTINEL_MIGRATION_PASSWORD']
    $env:SENTINEL_RUNTIME_PASSWORD = $values['SENTINEL_RUNTIME_PASSWORD']
    $env:SENTINEL_PG_PORT = [string]$integrationPort
    $env:SENTINEL_DB_URL = "jdbc:postgresql://127.0.0.1:$integrationPort/sentinel"
    $env:SENTINEL_DB_USER = 'sentinel_runtime'
    $env:SENTINEL_DB_PASSWORD = $values['SENTINEL_RUNTIME_PASSWORD']
    $env:SENTINEL_MIGRATION_DB_USER = 'sentinel_migrator'
    $env:SENTINEL_MIGRATION_DB_PASSWORD = $values['SENTINEL_MIGRATION_PASSWORD']
    $env:SENTINEL_RUN_POSTGRES_INTEGRATION = '1'
    $env:JAVA_TOOL_OPTIONS = '-Duser.timezone=UTC'

    $compose = @('-p', $projectName, '--env-file', $envFile, '-f', (Join-Path $repositoryRoot 'infrastructure\compose\compose.yaml'))
    docker compose @compose up -d --wait
    if ($LASTEXITCODE -ne 0) { throw 'The owned PostgreSQL service did not become healthy.' }

    Push-Location (Join-Path $repositoryRoot 'apps\control-plane')
    try {
        $savedErrorActionPreference = $ErrorActionPreference
        $ErrorActionPreference = 'Continue'
        $firstOutput = & .\mvnw.cmd -B test 2>&1
        $firstExitCode = $LASTEXITCODE
        $firstOutput | ForEach-Object { Write-Output $_ }
        $ErrorActionPreference = $savedErrorActionPreference
        if ($firstExitCode -ne 0) { throw 'The PostgreSQL-backed Java test suite failed.' }
        $ErrorActionPreference = 'Continue'
        $probeOutput = & .\mvnw.cmd -B -Dtest=PostgresOperationIntegrationTest#restartProbeRetainsStableOperationIdentity test 2>&1
        $probeExitCode = $LASTEXITCODE
        $probeOutput | ForEach-Object { Write-Output $_ }
        $ErrorActionPreference = $savedErrorActionPreference
        if ($probeExitCode -ne 0) { throw 'The database persistence probe could not be created.' }
        $probe = ($probeOutput | Select-String -Pattern 'SENTINEL_RESTART_PROBE_ID=([0-9a-f-]{36})' | Select-Object -Last 1).Matches.Groups[1].Value
        if (-not $probe) { throw 'The dedicated persistence-probe run did not emit its identity.' }

        docker compose @compose restart postgres
        if ($LASTEXITCODE -ne 0) { throw 'The PostgreSQL restart command failed.' }
        docker compose @compose up -d --wait postgres
        if ($LASTEXITCODE -ne 0) { throw 'PostgreSQL did not return healthy after restart.' }

        $env:SENTINEL_EXPECTED_RESTART_ID = $probe
        $ErrorActionPreference = 'Continue'
        $secondOutput = & .\mvnw.cmd -B -Dtest=PostgresOperationIntegrationTest#restartProbeRetainsStableOperationIdentity test 2>&1
        $secondExitCode = $LASTEXITCODE
        $secondOutput | ForEach-Object { Write-Output $_ }
        $ErrorActionPreference = $savedErrorActionPreference
        if ($secondExitCode -ne 0) { throw 'The operation identity did not survive the database restart.' }
    } finally { Pop-Location }
} finally {
    if ($compose) {
        docker compose @compose down -v | Out-Null
    }
    foreach ($name in $names) {
        if ($null -eq $previous[$name]) { Remove-Item -LiteralPath "Env:$name" -ErrorAction SilentlyContinue }
        else { [Environment]::SetEnvironmentVariable($name, $previous[$name], 'Process') }
    }
}
