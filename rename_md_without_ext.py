from pathlib import Path

base = Path(".")
ignored_dirs = {".venv", ".git", "__pycache__"}


def should_skip(path: Path) -> bool:
    return any(part in ignored_dirs for part in path.parts)


md_files = [p for p in base.rglob("*.md") if not should_skip(p)]
renamed = []
for p in md_files:
    new_path = p.with_suffix("")  # remove .md extension
    if new_path.exists():
        print(f"Skipping {p.name}: target {new_path.name} already exists")
        continue
    p.rename(new_path)
    renamed.append((p.name, new_path.name))

print("Renamed:", renamed)
