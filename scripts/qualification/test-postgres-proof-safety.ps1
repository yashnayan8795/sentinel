$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSScriptRoot 'PostgresProofSafety.psm1') -Force

$image = 'pgvector/pgvector:pg19-trixie@sha256:982950097fbc56a7e66f3e2a064d767c7421bd58cf879d9ea1e4be403e2bb837'
$labels = '{"sentinel.project":"SENTINEL","sentinel.purpose":"M0.3-postgres-proof","sentinel.owner":"SENTINEL-qualification-script"}' | ConvertFrom-Json
$mounts = @('{"Type":"volume","Name":"sentinel-m03-postgres19-data","Destination":"/var/lib/postgresql"}' | ConvertFrom-Json)
$bindings = '{"5432/tcp":[{"HostIp":"127.0.0.1","HostPort":"15432"}]}' | ConvertFrom-Json

function Assert-Rejected([scriptblock]$Action, [string]$Name) {
    try { & $Action } catch { return }
    throw "Safety regression: '$Name' was accepted."
}

$good = @{
    ContainerImage = $image
    ContainerLabels = $labels
    Mounts = $mounts
    PortBindings = $bindings
    VolumeLabels = $labels
    DatabaseIdentity = 'sentinel_qualification|sentinel_bootstrap'
    ExpectedImage = $image
    VolumeName = 'sentinel-m03-postgres19-data'
    DatabaseName = 'sentinel_qualification'
    Port = 15432
}
Assert-PostgresProofTarget @good

$bad = $good.Clone()
$bad.ContainerImage = 'postgres:latest'
Assert-Rejected { Assert-PostgresProofTarget @bad } 'unexpected image'

$bad = $good.Clone()
$bad.ContainerLabels = '{"sentinel.project":"OTHER"}' | ConvertFrom-Json
Assert-Rejected { Assert-PostgresProofTarget @bad } 'unrelated container ownership'

$bad = $good.Clone()
$bad.VolumeLabels = '{"sentinel.project":"OTHER"}' | ConvertFrom-Json
Assert-Rejected { Assert-PostgresProofTarget @bad } 'unrelated volume ownership'

$bad = $good.Clone()
$bad.DatabaseIdentity = 'other_database|sentinel_bootstrap'
Assert-Rejected { Assert-PostgresProofTarget @bad } 'wrong database identity'

$bad = $good.Clone()
$bad.PortBindings = '{"5432/tcp":[{"HostIp":"0.0.0.0","HostPort":"15432"}]}' | ConvertFrom-Json
Assert-Rejected { Assert-PostgresProofTarget @bad } 'non-loopback port exposure'

$bad = $good.Clone()
$bad.Mounts = @()
Assert-Rejected { Assert-PostgresProofTarget @bad } 'unexpected data volume'

Write-Output 'PostgreSQL target guard checks passed: valid target accepted; wrong image, labels, database, port exposure, and mount rejected.'
