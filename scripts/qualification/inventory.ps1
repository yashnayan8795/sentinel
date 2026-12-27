<#
.SYNOPSIS
  Emits a read-only host and qualification-tool inventory as JSON.
.DESCRIPTION
  Safe to repeat. Does not install, start, stop, or configure software or services.
  Optional CLI probes are limited to version/status/read-only inventory commands.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Continue'

function Get-CommandProbe {
    param(
        [Parameter(Mandatory)] [string] $Name,
        [string[]] $Arguments = @()
    )

    $command = Get-Command $Name -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $command) {
        return [pscustomobject]@{ command = $Name; installed = $false; path = $null; exit_code = $null; output = $null }
    }

    try {
        $output = @(& $command.Source @Arguments 2>&1 | ForEach-Object { $_.ToString() }) -join "`n"
        $output = $output.Replace([string][char]0, '')
        $exitCode = if ($null -ne $LASTEXITCODE) { $LASTEXITCODE } else { 0 }
        return [pscustomobject]@{
            command = $Name
            installed = $true
            path = $command.Source
            exit_code = $exitCode
            output = $output.Trim()
        }
    }
    catch {
        return [pscustomobject]@{
            command = $Name
            installed = $true
            path = $command.Source
            exit_code = $null
            output = $_.Exception.Message
        }
    }
}

$os = Get-CimInstance Win32_OperatingSystem
$computer = Get-CimInstance Win32_ComputerSystem
$processors = @(Get-CimInstance Win32_Processor | ForEach-Object {
    [pscustomobject]@{
        name = $_.Name.Trim()
        manufacturer = $_.Manufacturer
        physical_cores = $_.NumberOfCores
        logical_processors = $_.NumberOfLogicalProcessors
        virtualization_firmware_enabled = $_.VirtualizationFirmwareEnabled
        slat = $_.SecondLevelAddressTranslationExtensions
        vm_monitor_mode = $_.VMMonitorModeExtensions
    }
})
$gpus = @(Get-CimInstance Win32_VideoController | ForEach-Object {
    [pscustomobject]@{
        name = $_.Name
        adapter_ram_bytes_reported = $_.AdapterRAM
        driver_version = $_.DriverVersion
        video_processor = $_.VideoProcessor
    }
})
$drives = @(Get-CimInstance Win32_LogicalDisk -Filter 'DriveType=3' | ForEach-Object {
    [pscustomobject]@{
        device_id = $_.DeviceID
        filesystem = $_.FileSystem
        size_bytes = [int64]$_.Size
        free_bytes = [int64]$_.FreeSpace
    }
})

$toolProbes = @(
    (Get-CommandProbe 'java' @('-version')),
    (Get-CommandProbe 'mvn' @('-version')),
    (Get-CommandProbe 'python' @('--version')),
    (Get-CommandProbe 'py' @('--version')),
    (Get-CommandProbe 'pip' @('--version')),
    (Get-CommandProbe 'node' @('--version')),
    (Get-CommandProbe 'npm' @('--version')),
    (Get-CommandProbe 'git' @('--version')),
    (Get-CommandProbe 'docker' @('--version')),
    (Get-CommandProbe 'docker' @('compose', 'version')),
    (Get-CommandProbe 'docker' @('info', '--format', '{{.ServerVersion}}')),
    (Get-CommandProbe 'wsl' @('--status')),
    (Get-CommandProbe 'ollama' @('--version')),
    (Get-CommandProbe 'ollama' @('list')),
    (Get-CommandProbe 'kubectl' @('version', '--client', '--output=yaml')),
    (Get-CommandProbe 'helm' @('version', '--short'))
)

$result = [ordered]@{
    captured_at_utc = [DateTime]::UtcNow.ToString('o')
    computer_name = $env:COMPUTERNAME
    operating_system = [ordered]@{
        caption = $os.Caption
        version = $os.Version
        build_number = $os.BuildNumber
        architecture = $os.OSArchitecture
        last_boot_up_time = $os.LastBootUpTime
    }
    memory = [ordered]@{
        physical_bytes = [int64]$computer.TotalPhysicalMemory
        free_physical_bytes_at_capture = [int64]$os.FreePhysicalMemory * 1024
        total_visible_memory_bytes = [int64]$os.TotalVisibleMemorySize * 1024
    }
    processors = $processors
    graphics_adapters = $gpus
    fixed_drives = $drives
    virtualization = [ordered]@{
        hypervisor_present = $computer.HypervisorPresent
        processors = @($processors | ForEach-Object {
            [pscustomobject]@{
                virtualization_firmware_enabled = $_.virtualization_firmware_enabled
                slat = $_.slat
                vm_monitor_mode = $_.vm_monitor_mode
            }
        })
    }
    tools = $toolProbes
}

$result | ConvertTo-Json -Depth 8
