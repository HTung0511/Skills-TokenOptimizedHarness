param(
    [string]$InitProject = "",
    [ValidateSet('none', 'wordpress', 'nextjs-fullstack')]
    [string]$Pack = "none",
    [switch]$PruneGlobal
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$agentsFile = Join-Path $root "AGENTS.md"
$agentsSkills = Join-Path $root ".agents\skills"
$claudeSkills = Join-Path $root ".claude\skills"
$packsDir = Join-Path $root "packs"
$archiveDir = Join-Path $root "_archive"
$globalGeminiDir = Join-Path $env:USERPROFILE ".gemini"
$globalSkillsDir = Join-Path $globalGeminiDir "config\skills"
$globalClaudeDir = Join-Path $env:USERPROFILE ".claude"
$globalClaudeSkillsDir = Join-Path $globalClaudeDir "skills"

function Backup-IfDifferent {
    param([string]$SourceFile, [string]$DestFile, [string]$BackupPrefix)
    if ((Test-Path $DestFile) -and (Get-FileHash $SourceFile -Algorithm SHA256).Hash -ne (Get-FileHash $DestFile -Algorithm SHA256).Hash) {
        New-Item -ItemType Directory -Path $archiveDir -Force | Out-Null
        $stamp = Get-Date -Format "yyyy-MM-dd-HHmmss"
        Copy-Item -Path $DestFile -Destination (Join-Path $archiveDir "$stamp-$BackupPrefix.md") -Force
    }
}

if ($InitProject) {
    $templatesDir = Join-Path $root "templates"
    New-Item -ItemType Directory -Path $InitProject -Force | Out-Null
    foreach ($ledger in @("SPEC.md", "TASKS.md", "GLOSSARY.md", "WORKLOG.md")) {
        $src = Join-Path $templatesDir $ledger
        $dst = Join-Path $InitProject $ledger
        if ((Test-Path $src) -and -not (Test-Path $dst)) { Copy-Item -Path $src -Destination $dst }
    }
    $rulesDir = Join-Path $InitProject ".agents\rules"
    New-Item -ItemType Directory -Path $rulesDir -Force | Out-Null
    $ruleDst = Join-Path $rulesDir "project-rule.md"
    if (-not (Test-Path $ruleDst)) { Copy-Item -Path (Join-Path $templatesDir "project-rule.md") -Destination $ruleDst }

    $giDst = Join-Path $InitProject ".gitignore"
    if (-not (Test-Path $giDst)) {
        Set-Content -Path $giDst -Value "_archive/`r`nlogs/`r`n*.log`r`n.env`r`n.env.*`r`n!.env.example`r`n__pycache__/`r`n.claude/settings.local.json" -Encoding UTF8
    }
    $viDst = Join-Path $InitProject ".verifyignore"
    if (-not (Test-Path $viDst)) {
        Set-Content -Path $viDst -Value "wp-content/debug.log`r`nwp-content/cache/**`r`nwp-content/uploads/**`r`n*.log" -Encoding UTF8
    }
    Write-Output "Initialized project ledgers, rules, .gitignore, and .verifyignore in $InitProject (existing files preserved)"
    exit 0
}

if (-not (Test-Path $agentsFile)) { throw "Missing AGENTS.md at $agentsFile" }
if (-not (Test-Path $agentsSkills)) { throw "Missing .agents\skills at $agentsSkills" }

# 0. Switch Stack Pack in .agents\skills and update AGENTS.md Section 3
if (Test-Path $packsDir) {
    Get-ChildItem -Path $packsDir -Directory | ForEach-Object {
        Get-ChildItem -Path $_.FullName -Directory | ForEach-Object {
            $inAgents = Join-Path $agentsSkills $_.Name
            if (Test-Path $inAgents) { Remove-Item -Path $inAgents -Recurse -Force }
        }
    }
}

$packLine = "  - Active Pack (none): Chỉ nạp 8 Core Skills."
if ($Pack -ne "none") {
    $selectedPackDir = Join-Path $packsDir $Pack
    if (-not (Test-Path $selectedPackDir)) { throw "Missing pack directory: $selectedPackDir" }
    $packSkillNames = @()
    Get-ChildItem -Path $selectedPackDir -Directory | ForEach-Object {
        Copy-Item -Path $_.FullName -Destination (Join-Path $agentsSkills $_.Name) -Recurse -Force
        $packSkillNames += "``$($_.Name)``"
    }
    $packLine = "  - Active Pack ($Pack): $($packSkillNames -join ', ')."
}

$agentsContent = Get-Content -Path $agentsFile -Encoding UTF8
$updatedAgents = $agentsContent | ForEach-Object {
    if ($_ -match '^\s*-\s*(WordPress|Active Pack)') { $packLine } else { $_ }
}
Set-Content -Path $agentsFile -Value $updatedAgents -Encoding UTF8

$validSkills = @(Get-ChildItem -Path $agentsSkills -Directory | Select-Object -ExpandProperty Name)
if (@($validSkills).Count -eq 0) { throw "No skill directories found in $agentsSkills; aborting sync." }

# 1. Backup if changed, then sync AGENTS.md -> ~/.gemini/GEMINI.md and ~/.claude/CLAUDE.md
New-Item -ItemType Directory -Path $globalGeminiDir -Force | Out-Null
$gemDest = Join-Path $globalGeminiDir "GEMINI.md"
Backup-IfDifferent -SourceFile $agentsFile -DestFile $gemDest -BackupPrefix "gemini-global-backup"
Copy-Item -Path $agentsFile -Destination $gemDest -Force

New-Item -ItemType Directory -Path $globalClaudeDir -Force | Out-Null
$claudeDest = Join-Path $globalClaudeDir "CLAUDE.md"
Backup-IfDifferent -SourceFile $agentsFile -DestFile $claudeDest -BackupPrefix "claude-global-backup"
Copy-Item -Path $agentsFile -Destination $claudeDest -Force

# 2. Sync .agents\skills\* (prune local .claude\skills\ always; prune globals only with -PruneGlobal)
$targets = @(
    @{ Path = $globalSkillsDir; Prune = [bool]$PruneGlobal },
    @{ Path = $globalClaudeSkillsDir; Prune = [bool]$PruneGlobal },
    @{ Path = $claudeSkills; Prune = $true }
)
foreach ($entry in $targets) {
    $targetSkills = $entry.Path
    New-Item -ItemType Directory -Path $targetSkills -Force | Out-Null
    if ($entry.Prune) {
        Get-ChildItem -Path $targetSkills -Directory | Where-Object { $validSkills -notcontains $_.Name } | ForEach-Object {
            Remove-Item -Path $_.FullName -Recurse -Force
        }
    }
    Get-ChildItem -Path $agentsSkills -Directory | ForEach-Object {
        $dest = Join-Path $targetSkills $_.Name
        if (Test-Path $dest) { Remove-Item -Path $dest -Recurse -Force }
        Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
    }
}

Write-Output "Synced AGENTS.md -> $gemDest and $claudeDest (Pack=$Pack)"
Write-Output "Synced .agents\skills -> $globalSkillsDir, $globalClaudeSkillsDir, and $claudeSkills (PruneGlobal=$($PruneGlobal.IsPresent))"
