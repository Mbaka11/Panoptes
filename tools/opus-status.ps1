#Requires -Version 5.1
param([switch]$Watch)
$root = Join-Path $PSScriptRoot '../temp/opus'
do {
    $rows = @(Get-ChildItem "$root/*/*/status.json" -File -ErrorAction SilentlyContinue | ForEach-Object {
        try {
            $job = Get-Content -LiteralPath $_.FullName -Raw -ErrorAction Stop | ConvertFrom-Json -ErrorAction Stop
            if (!$job.Started) { return }
            if ($job.State -eq 'Running' -and !(Get-Process -Id $job.Launcher -ErrorAction SilentlyContinue)) {
                $job.State = 'Interrupted'
            }
            [pscustomobject]@{
                Started = ([datetime]$job.Started).ToLocalTime().ToString('yyyy-MM-dd HH:mm:ss')
                Run = $_.Directory.Parent.Name.Substring(0,8)
                Task = $job.Task
                Effort = $job.Effort
                State = $job.State
            }
        } catch { return }
    })
    if ($Watch -and ![Console]::IsOutputRedirected) { Clear-Host }
    if (!$rows.Count) { Write-Output 'No tracked Opus tasks yet.' }
    $rows | Sort-Object Started -Descending | Format-Table -AutoSize
    if ($Watch) { Start-Sleep -Seconds 2 }
} while ($Watch)
