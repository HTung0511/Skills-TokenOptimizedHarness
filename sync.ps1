$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$agentsFile = Join-Path $root "AGENTS.md"
$agentsSkills = Join-Path $root ".agents\skills"
$claudeSkills = Join-Path $root ".claude\skills"
$globalGeminiDir = "C:\Users\Admin\.gemini"
$globalSkillsDir = Join-Path $globalGeminiDir "config\skills"

if (-not (Test-Path $agentsFile)) { throw "Missing AGENTS.md at $agentsFile" }
if (-not (Test-Path $agentsSkills)) { throw "Missing .agents\skills at $agentsSkills" }

# 1. Sync AGENTS.md -> C:\Users\Admin\.gemini\GEMINI.md
New-Item -ItemType Directory -Path $globalGeminiDir -Force | Out-Null
Copy-Item -Path $agentsFile -Destination (Join-Path $globalGeminiDir "GEMINI.md") -Force

# 2. Sync .agents\skills\* -> C:\Users\Admin\.gemini\config\skills\*
New-Item -ItemType Directory -Path $globalSkillsDir -Force | Out-Null
Get-ChildItem -Path $agentsSkills -Directory | ForEach-Object {
    $dest = Join-Path $globalSkillsDir $_.Name
    if (Test-Path $dest) { Remove-Item -Path $dest -Recurse -Force }
    Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
}

# 3. Mirror .agents\skills\* -> .claude\skills\* (no symlinks/mklink)
New-Item -ItemType Directory -Path $claudeSkills -Force | Out-Null
Get-ChildItem -Path $agentsSkills -Directory | ForEach-Object {
    $dest = Join-Path $claudeSkills $_.Name
    if (Test-Path $dest) { Remove-Item -Path $dest -Recurse -Force }
    Copy-Item -Path $_.FullName -Destination $dest -Recurse -Force
}

Write-Output "Synced AGENTS.md -> $globalGeminiDir\GEMINI.md"
Write-Output "Synced .agents\skills -> $globalSkillsDir and $claudeSkills"
