from pathlib import Path

base = Path(".")
ignored_dirs = {".venv", ".git", "__pycache__"}


def should_skip(path: Path) -> bool:
    return any(part in ignored_dirs for part in path.parts)


md_files = [p for p in base.rglob("*.md") if not should_skip(p)]

for p in md_files:
    text = p.read_text(encoding="utf-8")
    lines = text.splitlines()
    # Remove any line that is a code fence marker
    non_fence = [ln for ln in lines if ln.strip() not in ("```markdown", "```")]
    new_text = "\n".join(non_fence)
    if new_text != text:
        p.write_text(new_text, encoding="utf-8")
        print(f"Updated: {p.name}")
    else:
        print(f"No change: {p.name}")
