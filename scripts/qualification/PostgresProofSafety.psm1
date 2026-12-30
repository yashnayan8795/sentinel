function Assert-ProofOwnership {
    param(
        [Parameter(Mandatory)] [object] $Labels,
        [Parameter(Mandatory)] [string] $ResourceName
    )
    $expected = @{
        'sentinel.project' = 'SENTINEL'
        'sentinel.purpose' = 'M0.3-postgres-proof'
        'sentinel.owner' = 'SENTINEL-qualification-script'
    }
    foreach ($key in $expected.Keys) {
        $property = $Labels.PSObject.Properties[$key]
        if ($null -eq $property -or $property.Value -ne $expected[$key]) {
            throw "$ResourceName ownership label '$key' did not match."
        }
    }
}

function Assert-PostgresProofTarget {
    param(
        [Parameter(Mandatory)] [string] $ContainerImage,
        [Parameter(Mandatory)] [object] $ContainerLabels,
        [Parameter(Mandatory)] [object[]] $Mounts,
        [Parameter(Mandatory)] [object] $PortBindings,
        [Parameter(Mandatory)] [object] $VolumeLabels,
        [Parameter(Mandatory)] [string] $DatabaseIdentity,
        [Parameter(Mandatory)] [string] $ExpectedImage,
        [Parameter(Mandatory)] [string] $VolumeName,
        [Parameter(Mandatory)] [string] $DatabaseName,
        [Parameter(Mandatory)] [int] $Port
    )
    if ($ContainerImage -ne $ExpectedImage) { throw 'Container image does not match the pinned proof image.' }
    Assert-ProofOwnership -Labels $ContainerLabels -ResourceName 'Container'
    Assert-ProofOwnership -Labels $VolumeLabels -ResourceName 'Volume'
    $dataMount = @($Mounts | Where-Object {
        $_.Type -eq 'volume' -and $_.Name -eq $VolumeName -and $_.Destination -eq '/var/lib/postgresql'
    })
    if ($dataMount.Count -ne 1) { throw 'Expected labeled PostgreSQL data volume is not mounted.' }
    $postgresBindings = @($PortBindings.'5432/tcp')
    if ($postgresBindings.Count -ne 1 -or $postgresBindings[0].HostIp -ne '127.0.0.1' -or
        [int]$postgresBindings[0].HostPort -ne $Port) {
        throw 'PostgreSQL port is not bound to the expected loopback address and port.'
    }
    if ($DatabaseIdentity -ne "$DatabaseName|sentinel_bootstrap") {
        throw 'PostgreSQL database/user identity did not match the expected proof target.'
    }
}

Export-ModuleMember -Function Assert-ProofOwnership, Assert-PostgresProofTarget
