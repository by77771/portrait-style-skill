#!/usr/bin/env python3
"""Build the downloadable Skill archive without external dependencies."""

from __future__ import annotations

import os
import shutil
import tempfile
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "codex" / "skills" / "portrait-style-skill"
OUTPUT_PATH = ROOT / "dist" / "portrait-style-skill.zip"


def add_tree(archive: zipfile.ZipFile, source: Path, destination: str) -> None:
    for path in sorted(source.rglob("*")):
        if path.is_file():
            relative = path.relative_to(source)
            archive.write(path, f"{destination}/{relative.as_posix()}")


def main() -> None:
    if not (SKILL_DIR / "SKILL.md").is_file():
        raise SystemExit("Missing skill entrypoint.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as temporary_directory:
        package_root = Path(temporary_directory)
        shutil.copytree(SKILL_DIR, package_root / "portrait-style-skill")
        shutil.copy2(
            ROOT / "installers" / "install-macos.command",
            package_root / "install-macos.command",
        )
        shutil.copy2(
            ROOT / "installers" / "install-windows.ps1",
            package_root / "install-windows.ps1",
        )
        shutil.copy2(
            ROOT / "installers" / "install-windows.bat",
            package_root / "install-windows.bat",
        )
        shutil.copy2(ROOT / "README.md", package_root / "README.md")
        for legal_file in ("LICENSE", "COMMERCIAL.md", "NOTICE.md"):
            source = ROOT / legal_file
            if source.is_file():
                shutil.copy2(source, package_root / legal_file)

        gallery = ROOT / "gallery.html"
        if gallery.is_file():
            shutil.copy2(gallery, package_root / "gallery.html")

        install_text = """Portrait Style Skill

macOS:
1. 双击 install-macos.command。
2. 如果系统阻止运行，右键该文件，选择“打开”。
3. 安装完成后重新打开 Codex。

Windows:
1. 双击 install-windows.bat。
2. 安装完成后重新打开 Codex。

使用:
在 Codex 中附加一张自拍，然后输入：
使用 $portrait-style-skill，把这张自拍生成冷蓝车库全身肖像。

看全部 21 种风格和完整提示词:
直接打开同一文件夹里的 gallery.html。
"""
        (package_root / "INSTALL.txt").write_text(install_text, encoding="utf-8")

        with zipfile.ZipFile(
            OUTPUT_PATH,
            mode="w",
            compression=zipfile.ZIP_DEFLATED,
            compresslevel=9,
        ) as archive:
            add_tree(archive, package_root, "")

    mode = os.stat(OUTPUT_PATH).st_mode
    os.chmod(OUTPUT_PATH, mode | 0o644)
    print(OUTPUT_PATH)


if __name__ == "__main__":
    main()

