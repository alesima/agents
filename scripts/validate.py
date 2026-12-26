#!/usr/bin/env python3
"""Validate every agent: frontmatter present, description non-empty,
mode valid, and no model pin (public agents are model-agnostic)."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODES = {"primary", "subagent", "all"}


def frontmatter(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return None
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return fields
        if line.startswith((" ", "\t")) or ":" not in line:
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip("\"'")
    return None


def unquoted_colon(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != "---":
        return False
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if line.startswith((" ", "\t")) or ":" not in line:
            continue
        key, _, value = line.partition(":")
        if key.strip() != "description":
            continue
        value = value.strip()
        if value.startswith((">", "|")):
            return False
        return ": " in value and not value.startswith(('"', "'"))
    return False


def main():
    errors = []
    agents = sorted((ROOT / "agents").glob("*.md"))
    if not agents:
        errors.append("no agent files found under agents/")
    for path in agents:
        fields = frontmatter(path)
        if fields is None:
            errors.append(f"{path.relative_to(ROOT)}: missing YAML frontmatter")
            continue
        if not fields.get("description"):
            errors.append(f"{path.relative_to(ROOT)}: empty description")
        if unquoted_colon(path):
            errors.append(f"{path.relative_to(ROOT)}: description contains ': ' unquoted — wrap the value in double quotes")
        mode = fields.get("mode", "all")
        if mode not in MODES:
            errors.append(f"{path.relative_to(ROOT)}: invalid mode {mode!r}")
        if "model" in fields:
            errors.append(
                f"{path.relative_to(ROOT)}: model pin present — public agents are model-agnostic (remove the model: line)"
            )
    if errors:
        print("\n".join(errors))
        return 1
    print(f"OK: {len(agents)} agents valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
