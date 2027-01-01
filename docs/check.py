"""Check the project guides and local Markdown links without network access."""

import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
guides = ["README.md", "AGENTS.md", "GLOSSARY.md", "docs/agents/domain.md",
          "docs/agents/issue-tracker.md", "docs/agents/triage-labels.md"]
for guide in guides:
    path = root / guide
    text = path.read_text(encoding="utf-8")
    if not text.startswith("# "):
        raise SystemExit(f"{guide} needs a title")
    for link in re.findall(r"\]\(([^)]+)\)", text):
        target = link.split("#", 1)[0]
        if target and "://" not in target and not (path.parent / target).exists():
            raise SystemExit(f"{guide} has a missing link to {target}")
print(f"Checked {len(guides)} guides")
