param(
    [string]$ContainerName = 'sentinel-m03-postgres',
    [string]$VolumeName = 'sentinel-m03-postgres19-data',
    [int]$Port = 15432
)

$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false
$image = 'pgvector/pgvector:pg19-trixie@sha256:982950097fbc56a7e66f3e2a064d767c7421bd58cf879d9ea1e4be403e2bb837'
$labels = @(
    'sentinel.project=SENTINEL',
    'sentinel.purpose=M0.3-postgres-proof',
    'sentinel.owner=SENTINEL-qualification-script'
)

$existing = @(docker container ls --all --filter "name=^/$ContainerName$" --format '{{.Names}}' 2>$null)
if ($existing -contains $ContainerName) { throw "Container '$ContainerName' already exists; refusing to reuse or alter it." }
$existingVolume = @(docker volume ls --filter "name=^$VolumeName$" --format '{{.Name}}' 2>$null)
if ($existingVolume -contains $VolumeName) { throw "Volume '$VolumeName' already exists; refusing to reuse or alter it." }

$createdVolume = $false
$createdContainer = $false
$bootstrapBytes = New-Object byte[] 36
$bootstrapRng = [System.Security.Cryptography.RandomNumberGenerator]::Create()
$bootstrapRng.GetBytes($bootstrapBytes)
$bootstrapPassword = [Convert]::ToBase64String($bootstrapBytes)
$bootstrapRng.Dispose()
try {
    $volumeArgs = @('volume', 'create')
    foreach ($label in $labels) { $volumeArgs += @('--label', $label) }
    $volumeArgs += $VolumeName
    & docker @volumeArgs | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the labeled proof volume.' }
    $createdVolume = $true

    $runArgs = @('run', '--detach', '--name', $ContainerName)
    foreach ($label in $labels) { $runArgs += @('--label', $label) }
    $runArgs += @(
        '--memory', '768m', '--cpus', '1', '--pids-limit', '128',
        '--publish', "127.0.0.1:${Port}:5432",
        '--mount', "type=volume,source=$VolumeName,target=/var/lib/postgresql",
        '--env', 'POSTGRES_DB=sentinel_qualification',
        '--env', 'POSTGRES_USER=sentinel_bootstrap',
        '--env', "POSTGRES_PASSWORD=$bootstrapPassword",
        $image
    )
    & docker @runArgs | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Could not start the pinned, constrained PostgreSQL proof container.' }
    $createdContainer = $true

    $ready = $false
    for ($attempt = 0; $attempt -lt 40; $attempt++) {
        docker exec $ContainerName pg_isready -U sentinel_bootstrap -d sentinel_qualification *> $null
        if ($LASTEXITCODE -eq 0) { $ready = $true; break }
        Start-Sleep -Milliseconds 500
    }
    if (-not $ready) { throw 'PostgreSQL did not become ready within 20 seconds.' }
    Write-Output "Started owned proof container '$ContainerName' with image digest pinned, loopback-only port, 768 MiB memory, 1 CPU and 128 PIDs."
}
catch {
    if ($createdContainer) {
        docker stop $ContainerName *> $null
        docker rm $ContainerName *> $null
    }
    if ($createdVolume) { docker volume rm $VolumeName *> $null }
    throw
}
finally {
    $bootstrapPassword = $null
    [Array]::Clear($bootstrapBytes, 0, $bootstrapBytes.Length)
}
