#!/usr/bin/env python3
"""Validate the marketplace, plugin, Skill, and prompt catalog."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
MARKETPLACE_PATH = ROOT / ".agents" / "plugins" / "marketplace.json"
PLUGIN_ROOT = ROOT / "codex"
PLUGIN_PATH = PLUGIN_ROOT / ".codex-plugin" / "plugin.json"
SKILL_ROOT = PLUGIN_ROOT / "skills" / "portrait-style-skill"
SKILL_PATH = SKILL_ROOT / "SKILL.md"
CATALOG_PATH = SKILL_ROOT / "references" / "styles.json"
UI_PATH = SKILL_ROOT / "agents" / "openai.yaml"
README_PATH = ROOT / "README.md"

REQUIRED_SKILL_FIELDS = {
    "id",
    "name",
    "subtitle",
    "summary",
    "scene",
    "wardrobe",
    "camera",
    "light",
    "post",
    "tags",
    "testedPrompt",
    "portablePrompt",
}


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def load_json(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail(f"missing {path.relative_to(ROOT)}")
    except json.JSONDecodeError as error:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {error}")


def parse_frontmatter(path: Path) -> dict[str, str]:
    text = path.read_text(encoding="utf-8")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail(f"missing YAML frontmatter in {path.relative_to(ROOT)}")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            fields[key.strip()] = value.strip().strip('"')
    return fields


def main() -> None:
    marketplace = load_json(MARKETPLACE_PATH)
    plugin = load_json(PLUGIN_PATH)
    catalog = load_json(CATALOG_PATH)

    if marketplace.get("name") != "portrait-style":
        fail("marketplace name must be portrait-style")
    if not marketplace.get("plugins"):
        fail("marketplace has no plugins")

    listed_plugin = marketplace["plugins"][0]
    if listed_plugin.get("name") != "portrait-style-skill":
        fail("marketplace plugin name must be portrait-style-skill")
    source_path = ROOT / (listed_plugin["source"]["path"].removeprefix("./"))
    if source_path.resolve() != PLUGIN_ROOT.resolve():
        fail("marketplace plugin source must resolve to ./codex")

    if plugin.get("name") != "portrait-style-skill":
        fail("plugin name must be portrait-style-skill")
    if plugin.get("skills") != "./skills/":
        fail("plugin skills path must be ./skills/")
    if not plugin.get("license"):
        fail("plugin license is missing")

    frontmatter = parse_frontmatter(SKILL_PATH)
    if frontmatter.get("name") != "portrait-style-skill":
        fail("SKILL.md name must be portrait-style-skill")
    if not frontmatter.get("description"):
        fail("SKILL.md description is missing")
    if "portrait" not in frontmatter["description"].lower():
        fail("SKILL.md description must identify the portrait use case")

    if not UI_PATH.is_file():
        fail("Skill UI metadata is missing")
    ui_text = UI_PATH.read_text(encoding="utf-8")
    if "$portrait-style-skill" not in ui_text:
        fail("default prompt must invoke $portrait-style-skill")

    skill_text = SKILL_PATH.read_text(encoding="utf-8")
    for step in range(1, 7):
        if f"第 {step} 步" not in skill_text:
            fail(f"guided Skill is missing step {step}")
    if "每次只问一个主要问题" not in skill_text:
        fail("guided Skill must ask one primary question at a time")

    readme_text = README_PATH.read_text(encoding="utf-8")
    for required_text in (
        "使用 $portrait-style-skill",
        "第 1 步",
        "第 6 步",
        "install-macos.command",
        "install-windows.bat",
    ):
        if required_text not in readme_text:
            fail(f"README is missing {required_text}")

    styles = catalog.get("styles", [])
    if len(styles) != 21:
        fail(f"expected 21 styles, found {len(styles)}")
    identifiers = [style.get("id") for style in styles]
    if len(set(identifiers)) != len(identifiers):
        fail("style identifiers must be unique")

    for style in styles:
        missing = REQUIRED_SKILL_FIELDS - set(style)
        if missing:
            fail(f"{style.get('id', '<unknown>')} is missing {sorted(missing)}")
        tested_prompt = style["testedPrompt"]
        portable_prompt = style["portablePrompt"]
        if len(tested_prompt) < 200 or len(portable_prompt) < 200:
            fail(f"{style['id']} prompt is too short")
        if "/Users/" in portable_prompt:
            fail(f"{style['id']} portable prompt contains a local path")
        if re.search(r"target-\d+(?:\.jpg)?|input\.png", portable_prompt):
            fail(f"{style['id']} portable prompt depends on a local reference file")

    print(
        "Validation passed: "
        f"{len(styles)} portrait styles, one plugin, one marketplace."
    )


if __name__ == "__main__":
    main()

