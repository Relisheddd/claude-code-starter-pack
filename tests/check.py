#!/usr/bin/env python3
"""Check the skill pack. Standard library only. Run: python3 tests/check.py"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAX_LINES = 50          # whole SKILL.md, including frontmatter
MAX_DESCRIPTION = 200   # characters; Claude Code itself cuts off at 1,536
ALLOWED = {"name", "description", "argument-hint", "disable-model-invocation"}
PERCENT = re.compile(r"\d\s*(?:%|percent\b)", re.I)  # no savings percentages


def parse_frontmatter(text):
    """Return (fields, errors) for the simple one-line `key: value` YAML used here."""
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}, ["first line must be ---"]
    if "---" not in lines[1:]:
        return {}, ["frontmatter has no closing ---"]
    end = lines.index("---", 1)
    fields, errors = {}, []
    for line in lines[1:end]:
        match = re.fullmatch(r"([a-z][a-z-]*): (\S.*)", line)
        if not match:
            errors.append(f"bad frontmatter line: {line!r}")
            continue
        key, value = match.group(1), match.group(2).strip()
        if key in fields:
            errors.append(f"duplicate field: {key}")
        if len(value) > 1 and value[0] == value[-1] == '"':
            value = value[1:-1]
        elif value[0] in "\"'[]{}>|*&!%#@`,?-" or ": " in value or " #" in value or value.endswith(":"):
            errors.append(f"{key}: value needs double quotes to be safe YAML")
        fields[key] = value
    if not "\n".join(lines[end + 1:]).strip():
        errors.append("no instructions after the frontmatter")
    return fields, errors


def check_skill(folder, text):
    """Return a list of problems with one SKILL.md."""
    fields, errors = parse_frontmatter(text)
    for key in sorted(set(fields) - ALLOWED):
        errors.append(f"unexpected field: {key}")
    if fields.get("name") != folder:
        errors.append(f"name {fields.get('name')!r} does not match folder {folder!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder):
        errors.append("folder name must be lowercase words joined by hyphens")
    description = fields.get("description", "")
    if not description:
        errors.append("description is missing")
    if len(description) > MAX_DESCRIPTION:
        errors.append(f"description is {len(description)} characters (max {MAX_DESCRIPTION})")
    if "<" in description or ">" in description:
        errors.append("description must not contain angle brackets")
    if fields.get("disable-model-invocation", "true") not in ("true", "false"):
        errors.append("disable-model-invocation must be true or false")
    count = len(text.splitlines())
    if count > MAX_LINES:
        errors.append(f"{count} lines (max {MAX_LINES})")
    if PERCENT.search(text):
        errors.append("contains a percentage")
    return errors


def check_readme(readme, names):
    """Every skill needs a table row and a place in both install lists."""
    errors = [f"no table row for /{n}" for n in names if f"\n| `/{n}` |" not in readme]
    bash = re.search(r"^for s in (.+); do$", readme, re.M)
    powershell = re.search(r"^foreach \(\$s in (.+)\) \{$", readme, re.M)
    listed = {
        "bash": bash.group(1).split() if bash else [],
        "PowerShell": re.findall(r'"([^"]+)"', powershell.group(1)) if powershell else [],
    }
    for shell, found in listed.items():
        if sorted(found) != sorted(names):
            errors.append(f"{shell} install list does not match skills/: {found}")
    if PERCENT.search(readme):
        errors.append("contains a percentage")
    return errors


def main():
    problems = []
    folders = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    names = [p.name for p in folders]
    if not names:
        problems.append("skills/: no skills found")
    for folder in folders:
        path = folder / "SKILL.md"
        if not path.is_file():
            problems.append(f"{folder.name}: SKILL.md is missing")
            continue
        text = path.read_text(encoding="utf-8")
        errors = check_skill(folder.name, text)
        problems += [f"{folder.name}: {e}" for e in errors]
        print(f"{'FAIL' if errors else 'ok  '} {folder.name} ({len(text.splitlines())} lines)")
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    problems += [f"README.md: {e}" for e in check_readme(readme, names)]
    licence = (ROOT / "LICENSE").read_text(encoding="utf-8")
    if not licence.startswith("MIT License") or "Ben Hersh" not in licence:
        problems.append("LICENSE: expected the MIT License with copyright Ben Hersh")
    for problem in problems:
        print("PROBLEM", problem)
    print("FAILED" if problems else f"PASSED: {len(names)} skills")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
