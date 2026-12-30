param(
    [string]$ContainerName = 'sentinel-m03-postgres',
    [string]$VolumeName = 'sentinel-m03-postgres19-data'
)

$ErrorActionPreference = 'Stop'
$expectedImage = 'pgvector/pgvector:pg19-trixie@sha256:982950097fbc56a7e66f3e2a064d767c7421bd58cf879d9ea1e4be403e2bb837'
$expectedLabels = @{
    'sentinel.project' = 'SENTINEL'
    'sentinel.purpose' = 'M0.3-postgres-proof'
    'sentinel.owner' = 'SENTINEL-qualification-script'
}

function Assert-OwnedContainer([string]$Name) {
    $json = docker inspect $Name --format '{{json .Config.Labels}}' 2>$null
    if ($LASTEXITCODE -ne 0) { throw "Container '$Name' was not found; nothing was removed." }
    $labels = $json | ConvertFrom-Json
    foreach ($key in $expectedLabels.Keys) {
        if ($labels.PSObject.Properties[$key].Value -ne $expectedLabels[$key]) { throw "Container '$Name' ownership label '$key' does not match; cleanup refused." }
    }
    $image = docker inspect $Name --format '{{.Config.Image}}'
    if ($LASTEXITCODE -ne 0 -or $image -ne $expectedImage) { throw "Container '$Name' image does not match the pinned proof image; cleanup refused." }
}

$containerExists = docker inspect $ContainerName 2>$null
if ($LASTEXITCODE -eq 0) {
    Assert-OwnedContainer $ContainerName
    docker stop $ContainerName | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Could not stop owned proof container.' }
    docker rm $ContainerName | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Could not remove owned proof container.' }
}
$volumeLabelsJson = docker volume inspect $VolumeName --format '{{json .Labels}}' 2>$null
if ($LASTEXITCODE -eq 0) {
    $volumeLabels = $volumeLabelsJson | ConvertFrom-Json
    foreach ($key in $expectedLabels.Keys) {
        if ($volumeLabels.PSObject.Properties[$key].Value -ne $expectedLabels[$key]) { throw "Volume '$VolumeName' ownership label '$key' does not match; cleanup refused." }
    }
    docker volume rm $VolumeName | Out-Null
    if ($LASTEXITCODE -ne 0) { throw 'Could not remove owned proof volume.' }
}
Write-Output 'Removed only the SENTINEL-labeled PostgreSQL proof container and volume.'
