<#
.SYNOPSIS
  One-click installer for B4++ Google Flow Stickman Studio on a new Windows laptop.
  Syncs skills, rules, and subagent definitions into ~/.gemini/config and ~/.claude.
  Pass -InstallCoreTools to also clone core GitHub tools (earshot, rea-video, moodreel,
  clipwing-skills) and install Python dependencies + Playwright Chromium.
#>
param(
    [switch]$InstallCoreTools
)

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

# 4. Optional: Clone Core GitHub Tools & Install Python Dependencies
if ($InstallCoreTools) {
    Write-Host "`n=== Installing Core GitHub Tools & Python Dependencies ===" -ForegroundColor Cyan
    $CoreRepos = @(
        @{ Name = "earshot";         Url = "https://github.com/Leonxlnx/earshot.git";    Dir = (Join-Path $env:USERPROFILE ".tools\earshot");         Venv = $true  },
        @{ Name = "rea-video";       Url = "https://github.com/JuneYaooo/rea-video.git"; Dir = (Join-Path $env:USERPROFILE ".rea-video");              Venv = $true  },
        @{ Name = "moodreel";        Url = "https://github.com/gnipbao/moodreel.git";    Dir = (Join-Path $env:USERPROFILE ".moodreel");               Venv = $true  },
        @{ Name = "clipwing-skills"; Url = "https://github.com/Clipwing/skills.git";     Dir = (Join-Path $env:USERPROFILE ".tools\clipwing-skills"); Venv = $false }
    )

    foreach ($r in $CoreRepos) {
        if (-not (Test-Path $r.Dir)) {
            Write-Host "  [Clone] $($r.Name) -> $($r.Dir)" -ForegroundColor Cyan
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $r.Dir) | Out-Null
            git clone $r.Url $r.Dir
        } else {
            Write-Host "  [Skip]  $($r.Name) already exists at $($r.Dir)" -ForegroundColor DarkGray
        }
        if ($r.Venv -and -not (Test-Path (Join-Path $r.Dir ".venv"))) {
            Write-Host "  [Venv]  Setting up Python .venv for $($r.Name)..." -ForegroundColor Cyan
            Push-Location $r.Dir
            try {
                if (Get-Command uv -ErrorAction SilentlyContinue) {
                    uv venv .venv
                    & ".\.venv\Scripts\python.exe" -m pip install -e .
                } else {
                    python -m venv .venv
                    & ".\.venv\Scripts\python.exe" -m pip install -e .
                }
            } finally {
                Pop-Location
            }
        }
    }

    Write-Host "  [Pip]   Installing pipeline-templates\requirements.txt..." -ForegroundColor Cyan
    python -m pip install -r (Join-Path $RepoRoot "pipeline-templates\requirements.txt")
    Write-Host "  [PW]    Installing Playwright Chromium (headless Tone.js BGM)..." -ForegroundColor Cyan
    python -m playwright install chromium
}

# 5. Environment quick-check
Write-Host "`n=== Environment Check ===" -ForegroundColor Cyan
foreach ($tool in @("python", "ffmpeg", "ffprobe", "node", "git", "uv", "yt-dlp")) {
    $cmd = Get-Command $tool -ErrorAction SilentlyContinue
    if ($cmd) {
        Write-Host "  [OK]      $tool -> $($cmd.Source)" -ForegroundColor Green
    } else {
        Write-Host "  [MISSING] $tool (lihat TOOLS_AND_GITHUB_DEPS.md)" -ForegroundColor Yellow
    }
}

foreach ($bin in @(
    @{ Name = "earshot";   Path = (Join-Path $env:USERPROFILE ".tools\earshot\.venv\Scripts\earshot.exe") },
    @{ Name = "rea-video"; Path = (Join-Path $env:USERPROFILE ".rea-video\.venv\Scripts\rea-video.exe") }
)) {
    if (Test-Path $bin.Path) {
        Write-Host "  [OK]      $($bin.Name) -> $($bin.Path)" -ForegroundColor Green
    } else {
        Write-Host "  [INFO]    $($bin.Name) belum ada (jalankan dengan -InstallCoreTools)" -ForegroundColor Yellow
    }
}

Write-Host "`n=== Selesai! Langkah Berikutnya ===" -ForegroundColor Cyan
Write-Host "1. Salin pipeline-templates\.env.example menjadi .env.local dan isi GEMINI_API_KEY."
Write-Host "2. Lihat TOOLS_AND_GITHUB_DEPS.md jika ingin memasang Tier 2/3 (Storytold, OpenDesign, codebase-memory-mcp, agy-fast)."
Write-Host "3. Buka prompts\PROMPTS_ALL_IN_ONE_COPYPASTE.md dan mulai produksi episode baru!"
