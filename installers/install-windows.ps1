$ErrorActionPreference = "Stop"

$ScriptDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$PackagedSkill = Join-Path $ScriptDirectory "portrait-style-skill"
$RepositorySkill = Join-Path $ScriptDirectory "..\codex\skills\portrait-style-skill"

if (Test-Path $PackagedSkill) {
    $SourceDirectory = (Resolve-Path $PackagedSkill).Path
} elseif (Test-Path $RepositorySkill) {
    $SourceDirectory = (Resolve-Path $RepositorySkill).Path
} else {
    Write-Host "未找到 portrait-style-skill 文件夹。请保留压缩包解压后的完整目录结构后重试。"
    Read-Host "按回车键关闭窗口"
    exit 1
}

if ($env:CODEX_HOME) {
    $CodexRoot = $env:CODEX_HOME
} else {
    $CodexRoot = Join-Path $HOME ".codex"
}

$SkillsDirectory = Join-Path $CodexRoot "skills"
$TargetDirectory = Join-Path $SkillsDirectory "portrait-style-skill"

New-Item -ItemType Directory -Force -Path $SkillsDirectory | Out-Null

if (Test-Path $TargetDirectory) {
    $BackupSuffix = Get-Date -Format "yyyyMMdd-HHmmss"
    $BackupDirectory = "$TargetDirectory.backup-$BackupSuffix"
    Move-Item $TargetDirectory $BackupDirectory
    Write-Host "旧版本已备份到：$BackupDirectory"
}

Copy-Item $SourceDirectory $TargetDirectory -Recurse

Write-Host ""
Write-Host "Portrait Style Skill 已安装到：$TargetDirectory"
Write-Host "重新打开 Codex 后，输入 `$portrait-style-skill 即可使用。"
Read-Host "按回车键关闭窗口"

