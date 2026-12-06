#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"

if [ -d "$SCRIPT_DIR/portrait-style-skill" ]; then
  SOURCE_DIR="$SCRIPT_DIR/portrait-style-skill"
elif [ -d "$SCRIPT_DIR/../codex/skills/portrait-style-skill" ]; then
  SOURCE_DIR="$(cd "$SCRIPT_DIR/../codex/skills/portrait-style-skill" && pwd)"
else
  echo "未找到 portrait-style-skill 文件夹。请保留压缩包解压后的完整目录结构后重试。"
  read -r -p "按回车键关闭窗口。"
  exit 1
fi

CODEX_ROOT="${CODEX_HOME:-$HOME/.codex}"
SKILLS_DIR="$CODEX_ROOT/skills"
TARGET_DIR="$SKILLS_DIR/portrait-style-skill"

mkdir -p "$SKILLS_DIR"

if [ -e "$TARGET_DIR" ]; then
  BACKUP_DIR="$TARGET_DIR.backup-$(date +%Y%m%d-%H%M%S)"
  mv "$TARGET_DIR" "$BACKUP_DIR"
  echo "旧版本已备份到：$BACKUP_DIR"
fi

ditto "$SOURCE_DIR" "$TARGET_DIR"

echo
echo "Portrait Style Skill 已安装到：$TARGET_DIR"
echo "重新打开 Codex 后，输入 \$portrait-style-skill 即可使用。"
read -r -p "按回车键关闭窗口。"

