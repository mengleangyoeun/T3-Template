"""Validate the template or an installed project layout."""
import re
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = {
    "team": "architect coordinator developer reviewer tester",
    "workflows": "small-task bug-fix feature-development code-review release",
    "orchestration": "capability-detection execution-modes fallback handoff role-assignment",
    "providers": "claude codex gemini generic",
}
SKILLS = ("evidence-driven-verification", "parallel-investigation",
          "requirements-discovery", "vertical-slice-implementation")
HOME = re.compile(r"(?i)(?:[a-z]:[\\/]+users[\\/]+|/(?:users|home)/)[\w.-]+")
REFERENCE = re.compile(r"(?<![./\w])(?:\.agents|docs|prompts)/[\w./-]+\.md\b")


def validate(root):
    root = root.resolve()
    errors = []
    required = ["AGENTS.md", "GEMINI.md", "CLAUDE.md", "docs/PROJECT_CONTEXT.md"]
    for group, names in REQUIRED.items():
        required.extend(f".agents/{group}/{name}.md" for name in names.split())
    required.extend(f".agents/skills/{name}/SKILL.md" for name in SKILLS)
    for name in required:
        if not (root / name).is_file():
            errors.append(f"Missing {name}")

    for file in root.rglob("*.md"):
        relative = file.relative_to(root)
        if ".git" in relative.parts:
            continue
        text = file.read_text(encoding="utf-8")
        if HOME.search(text):
            errors.append(f"{relative}: personal path")
        for link in re.findall(r"\]\(([^)\s]+)", text):
            path = unquote(link.split("#")[0])
            if not path or re.match(r"^\w+:", path):
                continue
            target = (file.parent / path).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f"{relative}: broken link {link}")
        for ref in REFERENCE.findall(text):
            if not (root / ref).is_file():
                errors.append(f"{relative}: missing reference {ref}")
        if file.name == "SKILL.md":
            match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
            try:
                meta = yaml.safe_load(match[1]) if match else None
            except yaml.YAMLError:
                meta = None
            if (not isinstance(meta, dict) or meta.get("name") != file.parent.name
                    or not isinstance(meta.get("description"), str)
                    or not meta["description"].strip()):
                errors.append(f"{relative}: invalid skill metadata")
    return errors


if __name__ == "__main__":
    problems = validate(ROOT)
    if problems:
        raise SystemExit("\n".join(problems))
    print("Template validation passed.")
