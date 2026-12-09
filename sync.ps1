param(
    [string]$InitProject = "",
    [ValidateSet('none', 'wordpress', 'nextjs-fullstack')]
    [string]$Pack = "none",
    [string]$TargetDir = "",
    [switch]$PruneGlobal
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$agentsFile = Join-Path $root "AGENTS.md"
$agentsSkills = Join-Path $root ".agents\skills"
$claudeSkills = Join-Path $root ".claude\skills"
$packsDir = Join-Path $root "packs"
$templatesDir = Join-Path $root "templates"
$archiveDir = Join-Path $root "_archive"
$globalGeminiDir = Join-Path $env:USERPROFILE ".gemini"
$globalSkillsDir = Join-Path $globalGeminiDir "config\skills"
$globalClaudeDir = Join-Path $env:USERPROFILE ".claude"
$globalClaudeSkillsDir = Join-Path $globalClaudeDir "skills"
$utf8NoBom = [System.Text.UTF8Encoding]::new($false)

function Backup-IfDifferent {
    param([string]$SourceFile, [string]$DestFile, [string]$BackupPrefix)
    if ((Test-Path $DestFile) -and (Get-FileHash $SourceFile -Algorithm SHA256).Hash -ne (Get-FileHash $DestFile -Algorithm SHA256).Hash) {
        New-Item -ItemType Directory -Path $archiveDir -Force | Out-Null
        $stamp = Get-Date -Format "yyyy-MM-dd-HHmmss"
        Copy-Item -Path $DestFile -Destination (Join-Path $archiveDir "$stamp-$BackupPrefix.md") -Force
    }
}

function Sync-SkillDirectory {
    param([string]$SourceSkills, [string]$DestSkills, [string[]]$ValidNames, [bool]$Prune)
    New-Item -ItemType Directory -Path $DestSkills -Force | Out-Null
    if ($Prune) {
        Get-ChildItem -Path $DestSkills -Directory | Where-Object { $ValidNames -notcontains $_.Name } | ForEach-Object {
            Remove-Item -Path $_.FullName -Recurse -Force
        }
    }
    Get-ChildItem -Path $SourceSkills -Directory | ForEach-Object {
        $dest = Join-Path $DestSkills $_.Name
        if (Test-Path $dest) { Remove-Item -Path $dest -Recurse -Force }
        Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
    }
}

function Build-PackAgentsText {
    param([string]$BaseText, [string]$PackName, [string[]]$SkillNames)
    $packLine = "  - Active Pack (none): Chỉ nạp 10 Core Skills."
    if ($PackName -ne "none") {
        $formatted = ($SkillNames | ForEach-Object { "``$_``" }) -join ', '
        $packLine = "  - Active Pack ($PackName): $formatted."
    }
    $lines = $BaseText -split "\r?\n"
    $updated = $lines | ForEach-Object {
        if ($_ -match '^\s*-\s*(WordPress|Active Pack)') { $packLine } else { $_ }
    }
    return ($updated -join "`r`n")
}

if ($InitProject) { $TargetDir = $InitProject }
if (-not (Test-Path $agentsFile)) { throw "Missing AGENTS.md at $agentsFile" }
if (-not (Test-Path $agentsSkills)) { throw "Missing .agents\skills at $agentsSkills" }

# Collect Core skills (exclude any pack skills)
$allPackSkillNames = @()
if (Test-Path $packsDir) {
    Get-ChildItem -Path $packsDir -Directory | ForEach-Object {
        Get-ChildItem -Path $_.FullName -Directory | ForEach-Object { $allPackSkillNames += $_.Name }
    }
}

$packSkillNames = @()
if ($Pack -ne "none") {
    $selectedPackDir = Join-Path $packsDir $Pack
    if (-not (Test-Path $selectedPackDir)) { throw "Missing pack directory: $selectedPackDir" }
    $packSkillNames = @(Get-ChildItem -Path $selectedPackDir -Directory | Select-Object -ExpandProperty Name)
}

if ($TargetDir) {
    $resolvedRoot = [System.IO.Path]::GetFullPath($root).TrimEnd('\', '/')
    $resolvedTarget = [System.IO.Path]::GetFullPath($TargetDir).TrimEnd('\', '/')
    if ($resolvedTarget -ieq $resolvedRoot) {
        throw "-TargetDir cannot equal the harness source repository ($root)."
    }

    New-Item -ItemType Directory -Path $TargetDir -Force | Out-Null
    $targetAgentsSkills = Join-Path $TargetDir ".agents\skills"
    $targetClaudeSkills = Join-Path $TargetDir ".claude\skills"
    New-Item -ItemType Directory -Path $targetAgentsSkills -Force | Out-Null

    $coreSkillDirs = Get-ChildItem -Path $agentsSkills -Directory | Where-Object { $allPackSkillNames -notcontains $_.Name }
    $targetValid = @($coreSkillDirs | Select-Object -ExpandProperty Name) + $packSkillNames

    Get-ChildItem -Path $targetAgentsSkills -Directory | Where-Object { $targetValid -notcontains $_.Name } | ForEach-Object {
        Remove-Item -Path $_.FullName -Recurse -Force
    }
    foreach ($dir in $coreSkillDirs) {
        $dest = Join-Path $targetAgentsSkills $dir.Name
        if (Test-Path $dest) { Remove-Item -Path $dest -Recurse -Force }
        Copy-Item -Path $dir.FullName -Destination $dest -Recurse -Force
    }
    if ($Pack -ne "none") {
        Get-ChildItem -Path (Join-Path $packsDir $Pack) -Directory | ForEach-Object {
            $dest = Join-Path $targetAgentsSkills $_.Name
            if (Test-Path $dest) { Remove-Item -Path $dest -Recurse -Force }
            Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
        }
    }
    Sync-SkillDirectory -SourceSkills $targetAgentsSkills -DestSkills $targetClaudeSkills -ValidNames $targetValid -Prune $true

    $baseAgentsText = [System.IO.File]::ReadAllText($agentsFile, $utf8NoBom)
    $targetAgentsText = Build-PackAgentsText -BaseText $baseAgentsText -PackName $Pack -SkillNames $packSkillNames
    [System.IO.File]::WriteAllText((Join-Path $TargetDir "AGENTS.md"), $targetAgentsText, $utf8NoBom)

    foreach ($entryFile in @("CLAUDE.md", "GEMINI.md")) {
        $srcEntry = Join-Path $root $entryFile
        if (Test-Path $srcEntry) {
            $txt = [System.IO.File]::ReadAllText($srcEntry, $utf8NoBom)
            [System.IO.File]::WriteAllText((Join-Path $TargetDir $entryFile), $txt, $utf8NoBom)
        }
    }

    $rulesDir = Join-Path $TargetDir ".agents\rules"
    New-Item -ItemType Directory -Path $rulesDir -Force | Out-Null
    $ruleDst = Join-Path $rulesDir "project-rule.md"
    if (-not (Test-Path $ruleDst)) { Copy-Item -Path (Join-Path $templatesDir "project-rule.md") -Destination $ruleDst }

    $giDst = Join-Path $TargetDir ".gitignore"
    if (-not (Test-Path $giDst)) {
        $targetGitignore = @"
# AI Harness & Local Agent Config
.agents/
.claude/
AGENTS.md
CLAUDE.md
GEMINI.md
SPEC.md
TASKS.md
GLOSSARY.md
WORKLOG.md
_archive/

# Logs, local IDE settings & secrets
logs/
*.log
.claude/settings.local.json
.env
.env.*
!.env.example
__pycache__/
"@
        [System.IO.File]::WriteAllText($giDst, $targetGitignore.TrimStart(), $utf8NoBom)
    }

    foreach ($ledger in @("SPEC.md", "TASKS.md", "GLOSSARY.md", "WORKLOG.md")) {
        $src = Join-Path $templatesDir $ledger
        $dst = Join-Path $TargetDir $ledger
        if ((Test-Path $src) -and -not (Test-Path $dst)) { Copy-Item -Path $src -Destination $dst }
    }

    Write-Output "Scaffolded harness & active pack ($Pack) into $TargetDir without mutating source repo"
    exit 0
}

# Source repo sync: switch Stack Pack in .agents\skills and update AGENTS.md (UTF-8 no BOM)
foreach ($pSkill in $allPackSkillNames) {
    $inAgents = Join-Path $agentsSkills $pSkill
    if (Test-Path $inAgents) { Remove-Item -Path $inAgents -Recurse -Force }
}
if ($Pack -ne "none") {
    Get-ChildItem -Path (Join-Path $packsDir $Pack) -Directory | ForEach-Object {
        Copy-Item -Path $_.FullName -Destination (Join-Path $agentsSkills $_.Name) -Recurse -Force
    }
}

$baseText = [System.IO.File]::ReadAllText($agentsFile, $utf8NoBom)
$newAgentsText = Build-PackAgentsText -BaseText $baseText -PackName $Pack -SkillNames $packSkillNames
[System.IO.File]::WriteAllText($agentsFile, $newAgentsText, $utf8NoBom)

$validSkills = @(Get-ChildItem -Path $agentsSkills -Directory | Select-Object -ExpandProperty Name)
if (@($validSkills).Count -eq 0) { throw "No skill directories found in $agentsSkills; aborting sync." }

# Backup if changed, then sync AGENTS.md -> ~/.gemini/GEMINI.md and ~/.claude/CLAUDE.md
New-Item -ItemType Directory -Path $globalGeminiDir -Force | Out-Null
$gemDest = Join-Path $globalGeminiDir "GEMINI.md"
Backup-IfDifferent -SourceFile $agentsFile -DestFile $gemDest -BackupPrefix "gemini-global-backup"
[System.IO.File]::WriteAllText($gemDest, $newAgentsText, $utf8NoBom)

New-Item -ItemType Directory -Path $globalClaudeDir -Force | Out-Null
$claudeDest = Join-Path $globalClaudeDir "CLAUDE.md"
Backup-IfDifferent -SourceFile $agentsFile -DestFile $claudeDest -BackupPrefix "claude-global-backup"
[System.IO.File]::WriteAllText($claudeDest, $newAgentsText, $utf8NoBom)

Sync-SkillDirectory -SourceSkills $agentsSkills -DestSkills $globalSkillsDir -ValidNames $validSkills -Prune ([bool]$PruneGlobal)
Sync-SkillDirectory -SourceSkills $agentsSkills -DestSkills $globalClaudeSkillsDir -ValidNames $validSkills -Prune ([bool]$PruneGlobal)
Sync-SkillDirectory -SourceSkills $agentsSkills -DestSkills $claudeSkills -ValidNames $validSkills -Prune $true

Write-Output "Synced AGENTS.md -> $gemDest and $claudeDest (Pack=$Pack)"
Write-Output "Synced .agents\skills -> $globalSkillsDir, $globalClaudeSkillsDir, and $claudeSkills (PruneGlobal=$($PruneGlobal.IsPresent))"
