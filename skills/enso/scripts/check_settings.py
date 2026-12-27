"""Checks that BMad accepts the project's settings and that every text in them reaches the pages its agents read.

Usage: python3 -I check_settings.py <project root> <folder of the bmad-method skills>

BMad's own check does not notice a misspelled field inside a nested table: BMad then leaves the text out. So this script
looks for each text of the settings in the pages that BMad makes from them.
"""

import fnmatch
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

PROJECT, SKILLS = (Path(arg).resolve() for arg in sys.argv[1:3])

# The BMad skills that the loop uses.
LOOP_SKILLS = ["bmad-agent-po", "bmad-agent-dev"]

# These values choose something. BMad does not print them as text.
NOT_TEXT = {"id", "match", "surface", "code"}


def bmad(script, skill, *args):
    command = ["uv", "run", "--no-cache", str(PROJECT / "_bmad/scripts" / script)]
    command += ["--project-root", str(PROJECT), "--no-workspace", "--skill", str(SKILLS / skill), *args]
    done = subprocess.run(command, capture_output=True, text=True)
    # BMad's check also fails when it finds an error in the settings. It then still prints its report, as JSON.
    if done.returncode != 0 and not done.stdout.startswith("{"):
        sys.exit(f"{script} failed for {skill}:\n{done.stdout}{done.stderr}")
    return done


def folded(text):
    return " ".join(text.split())


def texts(value, key=""):
    if isinstance(value, dict):
        for name, inner in value.items():
            yield from texts(inner, name)
    elif isinstance(value, list):
        for inner in value:
            yield from texts(inner, key)
    elif isinstance(value, str) and key not in NOT_TEXT:
        yield key, folded(value)


def settings(skill):
    """The project's files with settings for this skill, each with the part that is meant for it."""
    for name in (f"{skill}.toml", f"{skill}.user.toml", "rules.toml", "rules.user.toml"):
        file = PROJECT / "_bmad/custom" / name
        if not file.exists():
            continue
        content = tomllib.loads(file.read_text(encoding="utf-8"))
        if name.startswith("rules"):
            content = [rule for rule in content.get("rules", []) if matches(skill, rule.get("match", ""))]
        yield name, content


def matches(skill, patterns):
    patterns = [patterns] if isinstance(patterns, str) else patterns
    return any(fnmatch.fnmatchcase(skill, pattern) for pattern in patterns)


problems = []
for skill in LOOP_SKILLS:
    report = json.loads(bmad("resolve_customization.py", skill, "--check").stdout)
    problems += [f"{skill}: {found['message']}" for found in report["errors"] + report["warnings"]]
    if report["errors"]:
        continue  # BMad does not render a skill whose settings have errors.

    page = bmad("render_skill.py", skill, "--require-version", "2")
    problems += [f"{skill}: {line}" for line in page.stderr.splitlines() if line.startswith("setup:")]
    folder = re.search(rf"(/[^\s`\"]*/_bmad/render/{skill}/[^/\s]+/[^/\s`\"]+)/", page.stdout)
    if not folder:
        sys.exit(f"{skill}: the rendered skill does not name the folder of its pages")
    # Only the pages count. The folder's manifest.json also keeps the fields that BMad dropped.
    rendered = " ".join(folded(page.read_text(encoding="utf-8")) for page in Path(folder[1]).rglob("*.md"))

    for name, content in settings(skill):
        for key, text in texts(content):
            if text not in rendered:
                problems.append(f"{skill}: {name}: `{key}` does not reach an agent: {text[:90]}")
            if text.startswith("file:{project-root}/") and not any(PROJECT.glob(text.split("/", 1)[1])):
                problems.append(f"{skill}: {name}: `{key}` names a file that does not exist: {text}")

version = json.loads((SKILLS.parent / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))["version"]
print(f"bmad-method {version}")
print("\n".join(problems) or "All settings reach the agents.")
sys.exit(1 if problems else 0)
