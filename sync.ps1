param(
    [string]$InitProject = "",
    [switch]$PruneGlobal
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$agentsFile = Join-Path $root "AGENTS.md"
$agentsSkills = Join-Path $root ".agents\skills"
$claudeSkills = Join-Path $root ".claude\skills"
$globalGeminiDir = Join-Path $env:USERPROFILE ".gemini"
$globalSkillsDir = Join-Path $globalGeminiDir "config\skills"
$globalClaudeDir = Join-Path $env:USERPROFILE ".claude"
$globalClaudeSkillsDir = Join-Path $globalClaudeDir "skills"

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
    Write-Output "Initialized project ledgers and .agents\rules\project-rule.md in $InitProject (existing files preserved)"
    exit 0
}

if (-not (Test-Path $agentsFile)) { throw "Missing AGENTS.md at $agentsFile" }
if (-not (Test-Path $agentsSkills)) { throw "Missing .agents\skills at $agentsSkills" }

$validSkills = @(Get-ChildItem -Path $agentsSkills -Directory | Select-Object -ExpandProperty Name)
if (@($validSkills).Count -eq 0) { throw "No skill directories found in $agentsSkills; aborting sync." }

# 1. Sync AGENTS.md -> ~/.gemini/GEMINI.md and ~/.claude/CLAUDE.md
New-Item -ItemType Directory -Path $globalGeminiDir -Force | Out-Null
Copy-Item -Path $agentsFile -Destination (Join-Path $globalGeminiDir "GEMINI.md") -Force
New-Item -ItemType Directory -Path $globalClaudeDir -Force | Out-Null
Copy-Item -Path $agentsFile -Destination (Join-Path $globalClaudeDir "CLAUDE.md") -Force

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

Write-Output "Synced AGENTS.md -> $globalGeminiDir\GEMINI.md and $globalClaudeDir\CLAUDE.md"
Write-Output "Synced .agents\skills -> $globalSkillsDir, $globalClaudeSkillsDir, and $claudeSkills (PruneGlobal=$($PruneGlobal.IsPresent))"
