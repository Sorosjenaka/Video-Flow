<#
.SYNOPSIS
  One-click installer for B4++ Google Flow Stickman Studio on a new Windows laptop.
  Syncs skills, rules, and subagent definitions into ~/.gemini/config and ~/.claude.
#>

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $MyInvocation.MyCommand.Path

$GeminiCfg = Join-Path $env:USERPROFILE ".gemini\config"
$ClaudeCfg = Join-Path $env:USERPROFILE ".claude"

Write-Host "=== B4++ Google Flow Stickman Studio — New Laptop Installer ===" -ForegroundColor Cyan

# 1. Sync Skills to both ~/.gemini/config/skills and ~/.claude/skills
$SkillTargets = @(
    (Join-Path $GeminiCfg "skills"),
    (Join-Path $ClaudeCfg "skills")
)
foreach ($dstRoot in $SkillTargets) {
    New-Item -ItemType Directory -Force -Path $dstRoot | Out-Null
    Get-ChildItem -Path (Join-Path $RepoRoot "skills") -Directory | ForEach-Object {
        $target = Join-Path $dstRoot $_.Name
        Copy-Item -Path $_.FullName -Destination $target -Recurse -Force
        Write-Host "  [Skill] Installed $($_.Name) -> $target" -ForegroundColor Green
    }
}

# 2. Sync Rules to ~/.gemini/config/rules
$RulesDst = Join-Path $GeminiCfg "rules"
New-Item -ItemType Directory -Force -Path $RulesDst | Out-Null
Get-ChildItem -Path (Join-Path $RepoRoot "rules") -File | ForEach-Object {
    Copy-Item -Path $_.FullName -Destination (Join-Path $RulesDst $_.Name) -Force
    Write-Host "  [Rule]  Installed $($_.Name) -> $RulesDst" -ForegroundColor Green
}

# 3. Sync Subagents to ~/.gemini/config/agents
$AgentsDst = Join-Path $GeminiCfg "agents"
New-Item -ItemType Directory -Force -Path $AgentsDst | Out-Null
Get-ChildItem -Path (Join-Path $RepoRoot "agents") -File | ForEach-Object {
    Copy-Item -Path $_.FullName -Destination (Join-Path $AgentsDst $_.Name) -Force
    Write-Host "  [Agent] Installed $($_.Name) -> $AgentsDst" -ForegroundColor Green
}

# 4. Environment quick-check
Write-Host "`n=== Environment Check ===" -ForegroundColor Cyan
foreach ($tool in @("python", "ffmpeg", "ffprobe", "node", "git")) {
    $cmd = Get-Command $tool -ErrorAction SilentlyContinue
    if ($cmd) {
        Write-Host "  [OK]      $tool -> $($cmd.Source)" -ForegroundColor Green
    } else {
        Write-Host "  [MISSING] $tool (install sebelum mulai produksi)" -ForegroundColor Yellow
    }
}

$Earshot = Join-Path $env:USERPROFILE ".tools\earshot\.venv\Scripts\earshot.exe"
if (Test-Path $Earshot) {
    Write-Host "  [OK]      earshot -> $Earshot" -ForegroundColor Green
} else {
    Write-Host "  [INFO]    earshot belum terpasang di $Earshot (opsional, direkomendasikan untuk foley zero-horn)" -ForegroundColor Yellow
}

Write-Host "`n=== Selesai! Langkah Berikutnya ===" -ForegroundColor Cyan
Write-Host "1. Salin pipeline-templates\.env.example menjadi .env.local dan isi GEMINI_API_KEY."
Write-Host "2. Jalankan: pip install -r .\pipeline-templates\requirements.txt"
Write-Host "3. Buka prompts\PROMPTS_ALL_IN_ONE_COPYPASTE.md dan mulai dengan Prompt 0 atau Prompt 1!"
