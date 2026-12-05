param(
    [string]$Message = "chore(harness): sync and update workspace $(Get-Date -Format 'yyyy-MM-dd HH:mm')"
)

$ErrorActionPreference = "Continue"
$root = $PSScriptRoot
Set-Location -Path $root

$logsDir = Join-Path $root "logs"
$logFile = Join-Path $logsDir "push.log"
if (-not (Test-Path $logsDir)) {
    New-Item -ItemType Directory -Path $logsDir -Force | Out-Null
}

function Write-Log {
    param(
        [string]$Step,
        [string]$ExitCode,
        [string]$Text,
        [string]$Color = "Gray"
    )
    $timestamp = Get-Date -Format "yyyy-MM-dd HH:mm:ss"
    $line = "[$timestamp] [$Step] [$ExitCode] $Text"
    Add-Content -Path $logFile -Value $line -Encoding UTF8
    Write-Host $line -ForegroundColor $Color
}

function Invoke-LoggedCommand {
    param(
        [string]$Step,
        [scriptblock]$Command
    )
    $global:LASTEXITCODE = 0
    $output = @()
    $exitCode = 0

    try {
        $raw = & $Command 2>&1
        if ($null -ne $raw) {
            $output = @($raw | ForEach-Object { $_.ToString() })
        }
        $exitCode = if ($null -ne $LASTEXITCODE) { [int]$LASTEXITCODE } else { 0 }
    } catch {
        $output += $_.Exception.Message
        $exitCode = if ($LASTEXITCODE -and $LASTEXITCODE -ne 0) { [int]$LASTEXITCODE } else { 1 }
    }

    foreach ($line in $output) {
        if (-not [string]::IsNullOrWhiteSpace($line)) {
            $lineColor = if ($exitCode -ne 0) { "Yellow" } else { "DarkGray" }
            Write-Log -Step $Step -ExitCode $exitCode -Text $line -Color $lineColor
        }
    }

    return [PSCustomObject]@{
        ExitCode = $exitCode
        Output   = $output
    }
}

function Complete-Push {
    param(
        [bool]$Success,
        [string]$Summary,
        [int]$Code = 0
    )
    if ($Success) {
        Write-Log -Step "SUMMARY" -ExitCode $Code -Text "[SUCCESS] $Summary" -Color "Green"
    } else {
        Write-Log -Step "SUMMARY" -ExitCode $Code -Text "[FAILED - Check logs/push.log] $Summary" -Color "Red"
    }
    Read-Host "Press Enter to close..." | Out-Null
    exit $Code
}

Write-Log -Step "INIT" -ExitCode "0" -Text "Starting automated push pipeline in $root" -Color "Cyan"

# Step 1 — Local Sync
Write-Log -Step "STEP-1" -ExitCode "-" -Text "Running .\sync.ps1..." -Color "Cyan"
$syncRes = Invoke-LoggedCommand -Step "STEP-1" -Command { & (Join-Path $root "sync.ps1") }
if ($syncRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-1" -ExitCode $syncRes.ExitCode -Text "Local sync failed with exit code $($syncRes.ExitCode)." -Color "Red"
    Complete-Push -Success $false -Summary "Step 1 (Local Sync) failed." -Code $syncRes.ExitCode
}
Write-Log -Step "STEP-1" -ExitCode "0" -Text "Local sync completed." -Color "Green"

# Step 2 — Harness Self-Check
Write-Log -Step "STEP-2" -ExitCode "-" -Text "Running verify_project.py --self-check..." -Color "Cyan"
$checkRes = Invoke-LoggedCommand -Step "STEP-2" -Command {
    python ".agents/skills/web-and-code-delivery/scripts/verify_project.py" --self-check
}
if ($checkRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-2" -ExitCode $checkRes.ExitCode -Text "Harness self-check failed with exit code $($checkRes.ExitCode)." -Color "Red"
    Complete-Push -Success $false -Summary "Step 2 (Harness Self-Check) failed." -Code $checkRes.ExitCode
}
Write-Log -Step "STEP-2" -ExitCode "0" -Text "Harness self-check passed." -Color "Green"

# Step 3 — Git Status Check
Write-Log -Step "STEP-3" -ExitCode "-" -Text "Checking git status..." -Color "Cyan"
$statusRes = Invoke-LoggedCommand -Step "STEP-3" -Command { git status --porcelain }
if ($statusRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-3" -ExitCode $statusRes.ExitCode -Text "git status failed with exit code $($statusRes.ExitCode)." -Color "Red"
    Complete-Push -Success $false -Summary "Step 3 (Git Status Check) failed." -Code $statusRes.ExitCode
}

$hasChanges = ($statusRes.Output | Where-Object { -not [string]::IsNullOrWhiteSpace($_) }).Count -gt 0
if (-not $hasChanges) {
    Write-Log -Step "STEP-3" -ExitCode "0" -Text "Nothing to commit — working tree clean" -Color "Green"
    Start-Sleep -Seconds 2
    exit 0
}
Write-Log -Step "STEP-3" -ExitCode "0" -Text "Changes detected; proceeding to stage, commit, and push." -Color "Cyan"

# Step 4 — Stage, Commit & Push
Write-Log -Step "STEP-4-ADD" -ExitCode "-" -Text "Running git add . ..." -Color "Cyan"
$addRes = Invoke-LoggedCommand -Step "STEP-4-ADD" -Command { git add . }
if ($addRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-4-ADD" -ExitCode $addRes.ExitCode -Text "git add failed with exit code $($addRes.ExitCode)." -Color "Red"
    Complete-Push -Success $false -Summary "Step 4 (git add) failed." -Code $addRes.ExitCode
}

Write-Log -Step "STEP-4-COMMIT" -ExitCode "-" -Text "Running git commit -m `"$Message`"..." -Color "Cyan"
$commitRes = Invoke-LoggedCommand -Step "STEP-4-COMMIT" -Command { git commit -m $Message }
if ($commitRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-4-COMMIT" -ExitCode $commitRes.ExitCode -Text "git commit failed with exit code $($commitRes.ExitCode)." -Color "Red"
    Complete-Push -Success $false -Summary "Step 4 (git commit) failed." -Code $commitRes.ExitCode
}

$branchRes = Invoke-LoggedCommand -Step "STEP-4-BRANCH" -Command { git branch --show-current }
if ($branchRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-4-BRANCH" -ExitCode $branchRes.ExitCode -Text "Failed to detect current branch (exit code $($branchRes.ExitCode))." -Color "Red"
    Complete-Push -Success $false -Summary "Step 4 (git branch --show-current) failed." -Code $branchRes.ExitCode
}
$branch = ($branchRes.Output | Select-Object -First 1)
if ([string]::IsNullOrWhiteSpace($branch)) {
    $branch = "main"
} else {
    $branch = $branch.Trim()
}

Write-Log -Step "STEP-4-PUSH" -ExitCode "-" -Text "Running git push origin $branch..." -Color "Cyan"
$pushRes = Invoke-LoggedCommand -Step "STEP-4-PUSH" -Command { git push origin $branch }
if ($pushRes.ExitCode -ne 0) {
    Write-Log -Step "STEP-4-PUSH" -ExitCode $pushRes.ExitCode -Text "git push failed with exit code $($pushRes.ExitCode)." -Color "Red"
    Complete-Push -Success $false -Summary "Step 4 (git push origin $branch) failed." -Code $pushRes.ExitCode
}

Complete-Push -Success $true -Summary "Workspace synced, verified, committed, and pushed to origin/$branch." -Code 0
