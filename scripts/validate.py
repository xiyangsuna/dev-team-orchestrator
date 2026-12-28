#!/usr/bin/env python3
"""Validate dev-team-orchestrator skill pack structure."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = [
    "dev-team-orchestrator",
    "product-analyst",
    "system-architect",
    "frontend-engineer",
    "backend-engineer",
    "qa-engineer",
    "devops-engineer",
    "security-engineer",
    "code-reviewer",
]
MAIN_PHRASES = [
    "意图分析",
    "规模分级",
    "Skill 路由",
    "身份量身定制",
    "接口契约",
    "门禁",
    "交付报告",
    "新需求",
    "交付文档",
    "每角色意见",
]


def validate(root: Path = ROOT) -> list[str]:
    errors: list[str] = []
    for name in SKILLS:
        skill = root / "skills" / name / "SKILL.md"
        if not skill.exists():
            errors.append(f"missing skill: {name}")
            continue
        text = skill.read_text(encoding="utf-8")
        if not text.startswith("---"):
            errors.append(f"{name}: missing frontmatter")
        if f"name: {name}" not in text:
            errors.append(f"{name}: frontmatter name mismatch")
        front = text.split("---", 2)[1]
        if "description:" not in front:
            errors.append(f"{name}: missing description")
        for line in front.splitlines():
            if line.startswith("description:"):
                value = line[len("description:"):].strip()
                # Unquoted YAML plain scalars break on ': ' inside the value,
                # which makes skill installers silently skip the skill.
                if ": " in value and not value.startswith(('"', "'")):
                    errors.append(f"{name}: description must be quoted (contains ': ')")
    main = root / "skills" / "dev-team-orchestrator" / "SKILL.md"
    if main.exists():
        text = main.read_text(encoding="utf-8")
        for phrase in MAIN_PHRASES:
            if phrase not in text:
                errors.append(f"orchestrator missing mechanism: {phrase}")
        for name in SKILLS[1:]:
            if name not in text:
                errors.append(f"orchestrator does not route to: {name}")
    for rel in ("README.md", "LICENSE", "examples/new-requirement.md",
                "skills/dev-team-orchestrator/references/team-and-routing.md",
                "skills/dev-team-orchestrator/references/templates.md"):
        if not (root / rel).exists():
            errors.append(f"missing {rel}")
    return errors


def main() -> int:
    errors = validate()
    if errors:
        for e in errors:
            print(f"FAIL: {e}")
        return 1
    print(f"OK: {len(SKILLS)} skills valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
