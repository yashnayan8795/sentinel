param(
    [string]$ContainerName = 'sentinel-m03-postgres',
    [string]$VolumeName = 'sentinel-m03-postgres19-data',
    [int]$Port = 15432
)

$ErrorActionPreference = 'Stop'
$image = 'pgvector/pgvector:pg19-trixie@sha256:982950097fbc56a7e66f3e2a064d767c7421bd58cf879d9ea1e4be403e2bb837'
$labels = @(
    'sentinel.project=SENTINEL',
    'sentinel.purpose=M0.3-postgres-proof',
    'sentinel.owner=SENTINEL-qualification-script'
)

$existing = docker inspect $ContainerName 2>$null
if ($LASTEXITCODE -eq 0) { throw "Container '$ContainerName' already exists; refusing to reuse or alter it." }
$existingVolume = docker volume inspect $VolumeName 2>$null
if ($LASTEXITCODE -eq 0) { throw "Volume '$VolumeName' already exists; refusing to reuse or alter it." }

$createdVolume = $false
$createdContainer = $false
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
        '--env', 'POSTGRES_HOST_AUTH_METHOD=trust',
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
