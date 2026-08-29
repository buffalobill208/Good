# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

> Behavior/persona rules live in `AGENTS.md` (authoritative) and `README.md`. This file
> is the operational complement: repo layout, script commands, and gotchas Claude Code
> needs that those files don't cover. Avoid duplicating the working rules — when they
> change, update `AGENTS.md`.

## What this repository is

A personal recipe library (not a software project) plus a lightweight knowledge layer.
Recipes are Markdown files; a small set of Python utility scripts handle import and
cleanup (PDF→Markdown, URL scraping, fence stripping). There is no build, test suite,
or package manifest — work here is content curation plus occasional script runs.

This is not a git repository. There is no version control safety net, so treat
deletes and overwrites of recipe files as irreversible.

## Layout

- Recipe `.md` files live at the repo root and in topic folders (e.g. `Seafood Recipes/`).
- `Knowledge/` is the source-of-truth index, maintained by hand:
  - `Favorites.md` — current top dishes (linked Markdown entries)
  - `Preferences.md` — per-recipe variations, dislikes, substitutions, serving notes
  - `Protein-Tags.md` — recipes grouped by protein/main ingredient, plus a
    "Preference-Informed Tags" section
- `Shopping_Lists/`, `backup/` — generated/auxiliary content.
- PDFs and `*_page1_img0.png` files are source material or import artifacts.

Knowledge files use relative links with URL-encoded paths
(e.g. `[Bang bang chicken](../Bang%20bang%20chicken.md)`). Match this encoding when
adding entries — spaces become `%20`, `|` becomes `%7C`, `&` becomes `%26`.

## Common commands

Scripts run from the repo root using the local virtualenv. They take no arguments and
operate on the whole tree, skipping `.venv`, `.git`, and `__pycache__`.

```bash
source .venv/bin/activate

python pdf_to_md_batch.py        # convert every *.pdf to a sibling *.md, extracting images as PNGs
python strip_markdown_fences.py  # remove stray ```markdown / ``` fence lines from all *.md
python rename_md_without_ext.py  # strip the .md extension from recipe files (destructive rename)
python import_URL_recipe.py      # scrape a recipe URL (URL is hardcoded in the script — edit before running)
```

Find recipes by ingredient/protein with ripgrep, e.g. `rg -ni tofu` or
`rg -ni "shrimp|chicken|pork|beef"`.

## Recipe sourcing

- Every recipe provided or added to this repo must include its source (a URL, book/
  publication, or explicit note that it was generated/adapted with no source).
  Never hedge about provenance — state the source plainly, or state plainly that
  there isn't one.

## Gotchas

- `rename_md_without_ext.py` permanently removes the `.md` extension from files; only
  run it when the user explicitly wants extensionless recipe files.
- `import_URL_recipe.py` only prints headings and has its target URL hardcoded; it's a
  scratch scraper, not a general importer.
- `PRD_MiseMate_v0.md` is a product spec for a hypothetical app built around this
  workflow — it describes future product direction, not the current state of the repo.
- `config.toml` references `AGENTS.md` as a script for a separate local multi-agent
  setup; its `default_model` and agent definitions are unrelated to Claude Code.
