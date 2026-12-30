from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)]+)\)")
SKIP_PARTS = {".git", "node_modules", ".venv", "dist", "target"}


def main() -> int:
    files = [path for path in ROOT.rglob("*.md") if not SKIP_PARTS.intersection(path.parts)]
    broken: list[str] = []
    checked = 0
    for file in files:
        content = file.read_text(encoding="utf-8")
        for match in LINK.finditer(content):
            target = match.group(1).strip().split(maxsplit=1)[0].strip("<>")
            if target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            path_part = unquote(target.split("#", 1)[0])
            if not path_part:
                continue
            checked += 1
            if not (file.parent / path_part).exists():
                broken.append(f"{file.relative_to(ROOT)} -> {target}")
    print(f"Markdown files: {len(files)}; local links: {checked}; broken: {len(broken)}")
    for item in broken:
        print(item)
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
